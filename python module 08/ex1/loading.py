import importlib
import importlib.metadata
import importlib.util
import sys
from typing import Any

# Dictionary defining external dependencies required
# and their descriptive status message.
REQUERED_PACKAGES: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready",
    "matplotlib": "Visualization ready",
    "requests": "Network access ready",
}


def check_dependency(package_name: str) -> tuple[bool, str]:

    """ check if a packege is installed and takes it version """

    spec = importlib.util.find_spec(package_name)
    if spec is None:
        return False, ""
    try:
        version = importlib.metadata.version(package_name)
        return True, version
    except Exception:
        # Fallback if metadata does not find version installed
        try:
            mod = importlib.import_module(package_name)
            version = getattr(mod, "__version__", "unknown")
            return True, version
        except Exception:
            return True, "unknown"


def check_all_dependencies() -> dict[str, Any]:

    """Verified dependecies requered and imports modules"""

    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")
    missing: list[str] = []
    modules: dict[str, Any] = {}
    for pkg, description in REQUERED_PACKAGES.items():
        installed, version = check_dependency(pkg)
        if installed:
            print(f"[ok] {pkg} ({version}) {description}")
            modules[pkg] = importlib.import_module(pkg)
            if pkg == "matplotlib":
                importlib.import_module("matplotlib.pyplot")
        else:
            print(f"[MISSING] {pkg} - {description}")
            missing.append(pkg)
    if missing:
        print("ERROR: Missing required dependencies!")
        print("To install using pip, run:")
        print(" pip install -r requirement.txt")
        print("To install using Poetry, run:")
        print(" poetry install")
        sys.exit(1)

    return modules


def fetch_and_analyze_api(modules: dict[str, Any]) -> None:

    """ Fetches real metadata from an external REST API nad plots it. """

    request = modules["requests"]
    pd = modules["pandas"]
    plt = modules["matplotlib"].pyplot

    print("\nConnecting to Mainframe API...")
    url = "https://api.binance.com/api/v3/klines?symbol" \
          "=BTCUSDT&interval=1d&limit=30"

    # Send GET request to external REST API
    response = request.get(url, timeout=10)  # 10 seconds wait

    # Raise exception if status code is not 200 OK.
    response.raise_for_status()

    # Parse JSON payload directly into a python dictionary
    json_data = response.json()

    # Convert API metadata into a Pandas DataFrame
    df = pd.DataFrame(json_data)
    df["date"] = pd.to_datetime(df[0], unit="ms")
    df["value"] = df[4].astype(float)

    # Calculate rolling average over API response
    # windows 5 tell pandas to compare with the 4 before and create a promedy
    df["rolling_mean"] = df["value"].rolling(window=5).mean()

    # Plot API data, GENERATE VISUALIZACION
    print("Generating visualization...")
    plt.figure(figsize=(10, 5))  # size in inch 10*5
    plt.plot(
        df["date"],
        df["value"],
        alpha=0.4,
        color="limegreen",
        label="Raw API Stream"
    )
    plt.plot(
        df["date"],
        df["rolling_mean"],
        color="darkgreen",
        linewidth=2,
        label="Filtered Signal"
    )
    plt.title("Matrix API Data Stream")
    plt.xlabel("Date")
    plt.ylabel("Value")
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()

    output_filename: str = "matrix_analysis.png"
    plt.savefig(output_filename, dpi=150, bbox_inches="tight")
    plt.close()

    print("Analysis complete!")
    print(f"Results saved to: {output_filename}")


def main() -> None:
    try:
        modules = check_all_dependencies()
        fetch_and_analyze_api(modules)
    except Exception as err:
        print(f"Execution error: {err}")
        sys.exit(1)


if __name__ == "__main__":
    main()
