#!/usr/bin/env python3
"""Validador local, somente leitura, para Tatu Wallet LLM Wiki (OKF 0.3)."""
import argparse
from collections import Counter, defaultdict
from datetime import date, datetime
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from ruamel.yaml import YAML

RESERVED = {'index.md', 'log.md'}
SECRET_PATTERNS = {
    'chave privada PEM': r'-----BEGIN (?:[A-Z0-9]+ )*PRIVATE KEY-----',
    'token GitHub': r'\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b',
    'chave AWS': r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'URI com credenciais': r'(?i)\b(?:postgres(?:ql)?|mongodb(?:\+srv)?|rediss?|mysql)://[^\s:/@]+:[^\s/@]+@',
    'possível JWT': r'\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\b',
}


def forbidden_path(name):
    p = PurePosixPath(name.lower())
    return (any(x in {'raw', 'private', 'secrets', 'credentials', '.obsidian'} for x in p.parts)
            or (p.name.startswith('.env') and p.name != '.env.example')
            or p.name in {'credentials.json', 'secrets.json'}
            or p.suffix in {'.pem', '.key', '.p12', '.pfx', '.dump', '.backup', '.sqlite', '.sqlite3', '.pdf'})


def valid_timestamp(v):
    if isinstance(v, datetime):
        return v.tzinfo is not None
    if isinstance(v, date):
        return True
    if not isinstance(v, str):
        return False
    try:
        if re.fullmatch(r'\d{4}-\d{2}-\d{2}', v):
            date.fromisoformat(v)
            return True
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-]\d{2}:\d{2})', v):
            return False
        return datetime.fromisoformat(v.upper().replace('Z', '+00:00')).tzinfo is not None
    except ValueError:
        return False


def validate(repo, check_git=True):
    root = repo / 'wiki'
    errors, warnings = [], []
    stats = Counter()
    nodes, edges, titles = set(), defaultdict(set), defaultdict(list)
    files, available = [], set()
    def issue(level, f, msg):
        path = f.relative_to(repo).as_posix() if isinstance(f, Path) else f
        (errors if level == 'E' else warnings).append(f'{path}: {msg}')
    if not root.is_dir() or root.is_symlink():
        issue('E', 'wiki/', 'bundle inexistente ou link simbólico não permitido.')
        return stats, errors, warnings
    for base, dirs, names in os.walk(root, followlinks=False):
        folder = Path(base)
        for d in dirs[:]:
            p = folder / d
            if d.startswith('.') or p.is_symlink() or forbidden_path(p.relative_to(repo).as_posix()):
                dirs.remove(d)
                if not d.startswith('.'):
                    issue('E', p, 'diretório restrito ou link simbólico ignorado.')
        for n in names:
            p = folder / n
            if n.startswith('.'):
                continue
            if p.is_symlink() or forbidden_path(p.relative_to(repo).as_posix()):
                issue('E', p, 'arquivo restrito ou link simbólico ignorado.')
                continue
            available.add(p)
            if n.endswith('.md'):
                files.append(p)
    md = MarkdownIt('commonmark')
    yaml = YAML(typ='safe', pure=True)
    yaml.version = (1, 2)
    yaml.allow_duplicate_keys = False

    def resolve(f, value, source=False):
        if not isinstance(value, str) or not value.strip():
            issue('W', f, 'destino ou resource vazio/inválido.')
            return
        # Descritores de escopo sem caminho são permitidos em sources.
        if source and not (value.startswith(('/', './', '../')) or re.match(r'^[\w+.-]+:', value) or re.fullmatch(r'[^\s]+\.md', value)):
            stats['descriptors'] += 1
            return
        try:
            u = urlsplit(value)
        except ValueError:
            issue('E', f, 'URI malformada (valor omitido).')
            return
        if u.scheme or u.netloc:
            stats['external'] += 1
            return
        if not u.path:
            return  # âncoras não verificadas nesta versão
        path = unquote(u.path)
        dest = Path(os.path.abspath((root if path.startswith('/') else f.parent) / path.lstrip('/')))
        if not dest.is_relative_to(root):
            issue('W', f, 'referência fora do bundle; não acessada.')
            return
        stats['source_links' if source else 'links'] += 1
        if dest not in available and (dest / 'index.md') in available:
            dest /= 'index.md'
        if dest not in available:
            issue('E', f, 'destino interno inexistente ou não permitido (valor omitido).')
        elif dest != f:
            edges[f].add(dest)

    for f in sorted(files):
        stats['markdown'] += 1
        try:
            t = f.read_text(encoding='utf-8')
        except (OSError, UnicodeError):
            issue('E', f, 'não foi possível ler UTF-8.')
            continue
        for rule, pattern in SECRET_PATTERNS.items():
            for m in re.finditer(pattern, t):
                issue('E', f, f'{rule} na linha {t.count(chr(10), 0, m.start())+1}; valor oculto.')
        lines = t.splitlines()
        meta, body, has_front = {}, t, bool(lines and lines[0] == '---')
        if has_front:
            try:
                end = lines.index('---', 1)
                meta = yaml.load('\n'.join(lines[1:end]))
                if not isinstance(meta, dict):
                    raise ValueError('mapping required')
                body = '\n'.join(lines[end+1:])
            except Exception:
                issue('E', f, 'frontmatter inválido, incompleto ou com chave duplicada; detalhes omitidos.')
                continue
        if f.name == 'index.md':
            stats['indexes'] += 1
            if f.parent != root and has_front:
                issue('E', f, 'índice de subdiretório não deve ter frontmatter.')
            if f.parent == root and meta.get('okf_version') != '0.3':
                issue('E', f, 'projeto exige okf_version como string 0.3.')
        elif f.name == 'log.md':
            stats['logs'] += 1
            if has_front:
                issue('E', f, 'log.md não deve ter frontmatter.')
            dates = []
            for heading in re.findall(r'^##\s+(.+?)\s*$', body, re.M):
                try:
                    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', heading):
                        raise ValueError()
                    dates.append(date.fromisoformat(heading))
                except ValueError:
                    issue('E', f, 'cabeçalho de data inválido no log.')
            if dates != sorted(dates, reverse=True):
                issue('E', f, 'datas devem estar da mais recente à mais antiga.')
            if not dates:
                issue('W', f, 'log sem seções de data.')
        else:
            kind = meta.get('type')
            if not isinstance(kind, str) or not kind.strip():
                issue('W', f, 'não é conceito OKF (type ausente/inválido); revisar se intencional.')
            else:
                stats['knowledge'] += 1
                stats[{'concept':'concepts','comparison':'comparisons','laboratory':'labs','source':'sources','architecture':'architecture'}.get(kind,'other_types')] += 1
                nodes.add(f)
                if isinstance(meta.get('title'), str):
                    titles[meta['title'].strip().casefold()].append(f)
                for field in ('title', 'description', 'sources', 'generated'):
                    if not meta.get(field):
                        issue('W', f, f'campo {field} ausente; recomendado pelo projeto.')
        sources = meta.get('sources') or []
        if not isinstance(sources, list):
            sources = [sources]
        ids = set()
        for s in sources:
            if not isinstance(s, dict) or not s.get('resource'):
                issue('W', f, 'entrada sources sem resource válido.')
                continue
            sid = s.get('id')
            if isinstance(sid, str):
                if sid in ids:
                    issue('W', f, 'identificador de fonte duplicado.')
                ids.add(sid)
            resolve(f, s['resource'], source=True)
        generated = meta.get('generated')
        if generated and (not isinstance(generated, dict) or not generated.get('by') or not valid_timestamp(generated.get('at'))):
            issue('W', f, 'generated sem autor ou data válida.')
        if 'stale_after' in meta and meta['stale_after'] and not valid_timestamp(meta['stale_after']):
            issue('W', f, 'stale_after inválido.')
        for token in md.parse(body):
            for child in token.children or []:
                if child.type in ('link_open', 'image'):
                    resolve(f, child.attrGet('href' if child.type == 'link_open' else 'src'))
    start = root / 'index.md'
    if start not in available:
        issue('E', 'wiki/index.md', 'índice raiz exigido pelo projeto.')
    if root / 'log.md' not in available:
        issue('E', 'wiki/log.md', 'histórico exigido pelo projeto.')
    seen, stack = set(), [start]
    while stack:
        f = stack.pop()
        if f not in seen:
            seen.add(f)
            stack.extend(edges[f] - seen)
    for f in sorted(nodes - seen):
        issue('W', f, 'página não alcançável pelo índice raiz.')
    for group in titles.values():
        if len(group) > 1:
            for f in group:
                issue('W', f, 'título repetido; revisar possível duplicação.')
    if check_git:
        try:
            result = subprocess.run(['git', '-C', str(repo), 'ls-files', '-z'], capture_output=True, check=True, timeout=20)
            stats['git_checked'] = 1
            for name in result.stdout.decode('utf-8', errors='replace').split('\0'):
                if name and forbidden_path(name):
                    stats['restricted_tracked'] += 1
                    issue('E', 'Git', 'arquivo restrito rastreado (nome omitido); revisar git ls-files localmente.')
        except (OSError, subprocess.SubprocessError):
            issue('W', 'Git', 'não foi possível conferir os arquivos rastreados.')
    return stats, errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='raiz do repositório')
    parser.add_argument('--no-git', action='store_true', help='ignora a checagem de arquivos rastreados')
    args = parser.parse_args()
    s, errors, warnings = validate(args.root.resolve(), not args.no_git)
    print('=== TATU WALLET | LINT ===')
    for k, label in [('markdown','Arquivos Markdown'),('knowledge','Páginas de conhecimento'),('concepts','Conceitos'),('comparisons','Comparações'),('labs','Laboratórios'),('sources','Fontes'),('architecture','Arquitetura'),('indexes','Índices'),('logs','Logs'),('links','Links Markdown internos'),('source_links','Referências internas em sources'),('external','Referências externas não acessadas'),('restricted_tracked','Arquivos restritos rastreados')]:
        print(f'{label}: {s[k]}')
    print('Git conferido:', 'sim' if s['git_checked'] else 'não')
    for item in warnings:
        print('[AVISO]', item)
    for item in errors:
        print('[ERRO]', item)
    print(f'Erros: {len(errors)} | Avisos: {len(warnings)}')
    print('Resultado:', 'FALHOU' if errors else 'PASSOU COM AVISOS' if warnings else 'PASSOU')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main())
