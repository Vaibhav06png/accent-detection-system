import platform
import shutil
import subprocess
import sys


def get_command_version(command: str) -> str:
    """Return the first version line for a system command."""
    executable = shutil.which(command)

    if executable is None:
        return f"{command} is not available on PATH"

    try:
        result = subprocess.run(
            [command, "-version"],
            capture_output=True,
            text=True,
            check=False,
            timeout=10,
        )

        output = result.stdout.strip() or result.stderr.strip()

        if not output:
            return f"{command} was found, but returned no version information"

        return output.splitlines()[0]

    except (OSError, subprocess.SubprocessError) as error:
        return f"Unable to check {command}: {error}"


def main() -> None:
    """Run the initial project environment check."""
    print("=" * 60)
    print("MULTI-AGENT ACCENT DETECTION SYSTEM")
    print("=" * 60)

    print(f"Python version: {platform.python_version()}")
    print(f"Python executable: {sys.executable}")
    print(get_command_version("ffmpeg"))
    print(get_command_version("ffprobe"))

    print("=" * 60)
    print("Initial project setup completed successfully.")
    print("=" * 60)


if __name__ == "__main__":
    main()