from __future__ import annotations

from pathlib import Path
from typing import Literal

import typer
from rich.console import Console

from .compiler import (
    collect_export_diagnostics,
    compile_runtime_bundle,
    compile_voyage_export,
    write_export_report,
    write_json,
)
from .import_voyage import import_voyage_json
from .seed_vault import seed_full_vault
from .validator import validate_vault
from .vault_index import VaultIndex

app = typer.Typer(no_args_is_help=True)
console = Console()


@app.command()
def seed(
    vault: Path = typer.Option(..., help="Path to the Obsidian vault root."),
    overwrite: bool = typer.Option(
        False, help="Overwrite existing seeded files."),
) -> None:
    result = seed_full_vault(vault, overwrite=overwrite)
    console.print(
        f"[green]Seeded vault folders and starter notes:[/green] {vault}")
    console.print(f"Created/updated: {result['written']}")
    console.print(f"Skipped existing: {result['skipped']}")


@app.command()
def index(vault: Path = typer.Option(..., help="Path to the Obsidian vault root.")) -> None:
    idx = VaultIndex(vault).build()
    console.print(f"[green]Indexed {len(idx.objects)} notes.[/green]")
    console.print(f"IDs: {len(idx.by_id)}")
    console.print(f"Names: {len(idx.by_name)}")
    console.print(f"Types: {', '.join(sorted(idx.by_type))}")


@app.command()
def validate(
    vault: Path = typer.Option(..., help="Path to the Obsidian vault root."),
    strict: bool = typer.Option(
        False, help="Enable stricter validation checks."),
    warnings_as_errors: bool = typer.Option(
        False, help="Treat validation warnings as errors."),
) -> None:
    idx = VaultIndex(vault).build()
    report = validate_vault(
        idx, strict=strict, warnings_as_errors=warnings_as_errors)

    if report.errors:
        console.print("[red]Validation errors:[/red]")
        for error in report.errors:
            console.print(f"  [red]-[/red] {error}")

    if report.warnings:
        console.print("[yellow]Validation warnings:[/yellow]")
        for warning in report.warnings:
            console.print(f"  [yellow]-[/yellow] {warning}")

    if report.ok:
        console.print("[green]Validation passed.[/green]")
    else:
        raise typer.Exit(code=1)


@app.command("compile-runtime")
def compile_runtime(
    vault: Path = typer.Option(...),
    output: Path = typer.Option(...),
) -> None:
    idx = VaultIndex(vault).build()
    report = validate_vault(idx)

    if not report.ok:
        console.print(
            "[red]Cannot compile runtime bundle. Validation failed.[/red]")
        for error in report.errors:
            console.print(f"  [red]-[/red] {error}")
        raise typer.Exit(code=1)

    bundle = compile_runtime_bundle(idx)
    write_json(output, bundle)
    _write_report(idx, [output], report.warnings)
    console.print(f"[green]Wrote runtime bundle:[/green] {output}")


@app.command("compile-voyage")
def compile_voyage(
    vault: Path = typer.Option(...),
    output: Path = typer.Option(...),
) -> None:
    idx = VaultIndex(vault).build()
    report = validate_vault(idx)

    if not report.ok:
        console.print(
            "[red]Cannot compile Voyage export. Validation failed.[/red]")
        for error in report.errors:
            console.print(f"  [red]-[/red] {error}")
        raise typer.Exit(code=1)

    export = compile_voyage_export(idx)
    write_json(output, export)
    _write_report(idx, [output], report.warnings)
    console.print(f"[green]Wrote Voyage export:[/green] {output}")


@app.command("import-voyage")
def import_voyage(
    vault: Path = typer.Option(..., help="Path to the Obsidian vault root."),
    input: Path = typer.Option(...,
                               help="Path to the Voyage/Vantarum JSON source."),
    mode: Literal["create-only", "overwrite", "merge"] = typer.Option(
        "create-only", help="Import mode."
    ),
) -> None:
    report = import_voyage_json(vault, input, mode=mode)
    console.print(f"[green]Imported Voyage JSON:[/green] {input}")
    console.print(f"Created: {len(report.created)}")
    console.print(f"Updated: {len(report.updated)}")
    console.print(f"Skipped: {len(report.skipped)}")
    if report.warnings:
        console.print("[yellow]Import warnings:[/yellow]")
        for warning in report.warnings:
            console.print(f"  [yellow]-[/yellow] {warning}")


@app.command("report")
def report(vault: Path = typer.Option(..., help="Path to the Obsidian vault root.")) -> None:
    idx = VaultIndex(vault).build()
    diagnostics = collect_export_diagnostics(idx)
    console.print(f"[green]Indexed {len(idx.objects)} notes.[/green]")
    console.print("[bold]Count by type[/bold]")
    for object_type, count in diagnostics["countsByType"].items():
        console.print(f"  {object_type}: {count}")

    duplicate_names = {name: objs for name,
                       objs in idx.by_name.items() if len(objs) > 1}
    console.print("[bold]Duplicate names[/bold]")
    if duplicate_names:
        for name, objs in duplicate_names.items():
            typed_paths = ", ".join(
                f"{obj.type}:{obj.path.name}" for obj in objs)
            console.print(f"  {name}: {typed_paths}")
    else:
        console.print("  None")

    exportable = [obj for obj in idx.objects if _has_any_export(obj.metadata)]
    non_exportable = [
        obj for obj in idx.objects if not _has_any_export(obj.metadata)]
    console.print(f"[bold]Exportable objects:[/bold] {len(exportable)}")
    console.print(
        f"[bold]Non-exportable objects:[/bold] {len(non_exportable)}")

    console.print("[bold]Unresolved links[/bold]")
    if diagnostics["unresolvedLinks"]:
        for item in diagnostics["unresolvedLinks"]:
            console.print(f"  {item['path']} -> [[{item['link']}]]")
    else:
        console.print("  None")

    connected = sorted(idx.objects, key=lambda obj: len(
        obj.outbound_links), reverse=True)[:5]
    console.print("[bold]Most connected notes[/bold]")
    for obj in connected:
        console.print(
            f"  {obj.path.relative_to(idx.root)}: {len(obj.outbound_links)} outbound links")


def _write_report(idx: VaultIndex, generated_paths: list[Path], warnings: list[str]) -> None:
    write_export_report(idx.root / "09_Exports" / "export_report.md",
                        idx, generated_paths=generated_paths, warnings=warnings)


def _has_any_export(metadata: dict[str, object]) -> bool:
    export = metadata.get("export", {})
    if not isinstance(export, dict):
        return True
    return bool(export.get("voyage", True) or export.get("bespoke", True))


if __name__ == "__main__":
    app()
