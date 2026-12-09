from importlib.metadata import distributions
from pathlib import Path
from shutil import copy2


def main() -> None:
    target = Path("third-party-notices")
    target.mkdir(exist_ok=True)
    for dist in distributions():
        package = dist.metadata.get("Name") or "unnamed"
        destination = target / package
        for path in dist.files or ():
            if ".dist-info" not in path.as_posix():
                continue
            name = path.name.upper()
            if not any(part.lower() == "licenses" for part in path.parts) and not name.startswith(
                ("LICENSE", "COPYING", "NOTICE")
            ):
                continue
            source = Path(dist.locate_file(path))
            if not source.is_file():
                continue
            selected = destination / Path(*path.parts[1:])
            selected.parent.mkdir(parents=True, exist_ok=True)
            copy2(source, selected)
    copy2("MODEL-LICENSE", target / "MediaPipe-PoseLandmarker-Lite-Apache-2.0.txt")


if __name__ == "__main__":
    main()
