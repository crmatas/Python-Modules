import sys
import site
import os


def is_in_venv() -> bool:
    "proves if the script is runned in a virtual env"
    return sys.prefix != sys.base_prefix or hasattr(sys, "real_prefix")


def main() -> None:
    try:
        is_venv: bool = is_in_venv()
        py_executable: str = sys.executable

        if not is_venv:
            print("MATRIX STATUS: You are still plugged in")
            print("")
            print(f"current Python: {py_executable}")
            print("Virtual enviroment: None detected")
            print("")
            print("Warning you are in the global enviroment!")
            print("The machines can see everything you install!")
            print("")
            print("To enter the construct, run:")
            print("python3 -m venv matrix_env")
            print("source matrix_env/bin/activate # On Unix")
            print("matrix_env/Scripts/activate # On Windows")
            print("")
            print("Then run this programme again")
        else:
            env_path: str = sys.prefix
            env_name: str = os.path.basename(env_path)
            site_pkgs: list[str] = site.getsitepackages()
            pkg_path: str = site_pkgs[0] if site_pkgs else "N/A"

            print("MATRIX STATUS: Welcome to the construct")
            print("")
            print(f"current Python: {py_executable}")
            print(f"virtual enviroment: {env_name}")
            print(f"Enviroment path: {env_path}")
            print("")
            print("SUCCESS: you are in an isolated enviroment!")
            print(
                "Safe to install packages without affecting "
                "the global system"
                )
            print("")
            print("Package installation path:")
            print(f"{pkg_path}")
    except Exception as err:
        print(f"Error al analizar el entorno: {err}")


if __name__ == "__main__":
    main()
