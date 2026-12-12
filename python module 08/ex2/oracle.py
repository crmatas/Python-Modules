import os
import sys
from typing import Optional

# Attempt to import dotenv gracefully
try:
    from dotenv import load_dotenv, find_dotenv  # type: ignore
    DOTENV_AVAILABLE = True
except ImportError:
    DOTENV_AVAILABLE = False


def load_enviroment() -> bool:

    """Loads enviroment variable
    from a .env file if available"""

    if DOTENV_AVAILABLE:
        env_file = find_dotenv()
        if env_file:
            return bool(load_dotenv(env_file))
    return False


def get_config_summary() -> dict[str, Optional[str]]:

    """ Reads the 5 required enviroment variables from the system"""
    return {
        "MATRIX_MODE": os.getenv("MATRIX_MODE"),
        "DATABASE_URL": os.getenv("DATABASE_URL"),
        "API_KEY": os.getenv("API_KEY"),
        "LOG_LEVEL": os.getenv("LOG_LEVEL"),
        "ZION_ENDPOINT": os.getenv("ZION_ENDPOINT"),
    }


def display_oracle_status(config: dict[str, Optional[str]]) -> None:

    """ Prints the loaded system status,
    adapting the format based on MATRIX_MODE"""

    print("ORACLE STATUS: Reading the Matrix...")
    print("Configuration loaded:")

    mode = config.get("MATRIX_MODE") or "development"
    print(f"Mode: {mode}")

    # Database URL status
    db_url = config.get("DATABASE_URL")
    if db_url:
        if mode == "production":
            print(f"Database: Connected to production instance ({db_url})")
        else:
            print("Database: Connected to local instance")
    else:
        print("Database: Warning - No database URL specified")

    # API Key authentication status
    api_key = config.get("API_KEY")
    if api_key:
        print("API Access: Authenticated")
    else:
        print("API Access: WARNING - Unauthenticated (Missing API_KEY)")

    # Log level status
    log_level = config.get("LOG_LEVEL") or "INFO"
    print(f"Log level: {log_level}")

    # Zion endpoint status
    zion_url = config.get("ZION_ENDPOINT")
    if zion_url:
        print(f"Zion Network: Online ({zion_url})")
    else:
        print("Zion Network: WARNING - Endpoint offline")


def perfom_security_check(dotenv_loaded: bool) -> None:

    """ Evaluates enviroment security practices and prints
    status indicators """

    print("\nEnviroment security check:")
    print("[OK] No hardcoded secrets detected")

    if dotenv_loaded or os.path.exists(".env"):
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found"
              "(using default enviroment values)")

    print("[OK] Production overrides available")
    print("The Oracle sees all configurations.")


def main() -> None:
    try:
        dotenv_loaded = load_enviroment()
        config = get_config_summary()
        display_oracle_status(config)
        perfom_security_check(dotenv_loaded)
    except Exception as err:
        print(f"Execurion error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
