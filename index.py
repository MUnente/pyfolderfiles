from pathlib import Path

ROOT_DEFAULT = Path("C:/")


def read_target_directory() -> Path:
    message = (
        "Informe a pasta que contem os arquivos a renomear "
        "(relativa a C:/ ou caminho completo): "
    )
    user_input = input(message).strip()
    if not user_input:
        raise ValueError("Nenhum caminho informado.")

    target = Path(user_input)
    if not target.is_absolute():
        target = ROOT_DEFAULT / target

    return target.expanduser()


def rename_files(target_dir: Path):
    renamed = []
    skipped_dirs = []
    skipped_existing = []
    already_jpg = []

    for entry in target_dir.iterdir():
        if entry.is_dir():
            skipped_dirs.append(entry.name)
            continue

        new_path = entry.with_suffix(".jpg")
        if new_path == entry:
            already_jpg.append(entry.name)
            continue

        if new_path.exists():
            skipped_existing.append(entry.name)
            continue

        entry.rename(new_path)
        renamed.append((entry.name, new_path.name))

    return {
        "renamed": renamed,
        "skipped_dirs": skipped_dirs,
        "skipped_existing": skipped_existing,
        "already_jpg": already_jpg,
    }


def print_summary(target_dir: Path, summary: dict):
    print("Arquivos renomeados:")
    for old, new in summary["renamed"]:
        print(f"  {old} -> {new}")

    if summary["already_jpg"]:
        print("Itens ja com extensao .jpg (sem alteracao):")
        for name in summary["already_jpg"]:
            print(f"  {name}")

    if summary["skipped_existing"]:
        print("Itens ignorados porque o destino ja existe:")
        for name in summary["skipped_existing"]:
            print(f"  {name}")

    if summary["skipped_dirs"]:
        print("Pastas ignoradas:")
        for name in summary["skipped_dirs"]:
            print(f"  {name}")

    print("\nListagem final da pasta:")
    for name in sorted(item.name for item in target_dir.iterdir()):
        print(f"  {name}")


def main():
    try:
        target_dir = read_target_directory()

        if not target_dir.exists():
            print(f"Ocorreu um erro: diretorio nao encontrado: {target_dir}")
            return

        if not target_dir.is_dir():
            print(f"Ocorreu um erro: o caminho informado nao eh um diretorio: {target_dir}")
            return

        summary = rename_files(target_dir)
        print_summary(target_dir, summary)

    except ValueError as exc:
        print(f"Ocorreu um erro: {exc}")
    except FileNotFoundError as exc:
        print(f"Ocorreu um erro: {exc}")
    except PermissionError as exc:
        print(f"Ocorreu um erro de permissao: {exc}")
    except OSError as exc:
        print(f"Ocorreu um erro inesperado: {exc}")


if __name__ == "__main__":
    main()

