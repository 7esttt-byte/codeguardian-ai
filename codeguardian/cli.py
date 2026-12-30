"""
Command Line Interface
"""

import click
from codeguardian.scanner import CodeScanner


@click.group()
def cli():
    """CodeGuardian AI - Code Protection System"""
    pass


@cli.command()
@click.argument('path', type=click.Path(exists=True))
def scan(path):
    """Scan code for issues"""
    scanner = CodeScanner()
    result = scanner.scan_file(path)
    click.echo(f"Scanned: {result['filename']}")
    click.echo(f"Status: {result['status']}")
    click.echo(f"Issues: {len(result['issues'])}")


if __name__ == '__main__':
    cli()
