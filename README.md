# Python Modules

This repository contains standalone exercises from Python modules 0 to 9. Each
exercise is a small program or set of related classes; the repository is not a
single application.

## Module overview

| Module | Topics |
| --- | --- |
| `python module 0` | Python fundamentals: input/output, variables, arithmetic, conditions, loops, and basic functions. |
| `python module 01` | Data structures, types, functions, plant growth, factories, and simple analytics. |
| `python module 02` | Exception handling, raising errors, custom exceptions, and cleanup with `finally`. |
| `python module 03` | Command-line input, coordinates, inventory, achievements, data streams, and transformations. |
| `python module 04` | Text and file handling, archives, streams, and vault-style access checks. |
| `python module 05` | Data processing, stream handling, and processing pipelines. |
| `python module 06` | Object-oriented alchemy exercises: elements, potions, transmutation, and distillation. |
| `python module 07` | Creature factories, capabilities, battle strategies, exceptions, and tournament simulations. |
| `python module 08` | Virtual-environment checks, data loading and visualization, and environment-based configuration. |
| `python module 09` | Pydantic data validation for space stations, alien contacts, and crew missions. |

## Running exercises

Use Python 3 and run each exercise from the repository root. Replace the path
with the script you want to try:

```bash
python3 "python module 0/main.py"
python3 "python module 01/ex0/ft_garden_intro.py"
python3 "python module 07/tournament.py"
python3 "python module 08/ex0/construct.py"
python3 "python module 09/ex0/space_station.py"
```

Some exercises prompt for input. Most can be run directly and do not require
third-party packages.

## Module 08 dependencies

The data-loading exercise uses pandas, NumPy, Matplotlib, and Requests. Create
an isolated environment and install its dependencies before running it:

```bash
cd "python module 08/ex1"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt requests
python loading.py
```

On Windows, activate the environment with `.venv\Scripts\activate` instead.
Running `loading.py` from this directory saves its chart here as
`matrix_analysis.png`.

The Oracle configuration exercise uses `python-dotenv` to load optional local
settings:

```bash
cd "python module 08/ex2"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n .env.example .env
python oracle.py
```

Keep personal values in `.env`; do not commit that file. The `.env.example`
file is provided as a template.

## Module 09 dependencies

Module 09 uses Pydantic for data validation. Create an isolated environment and
install the module requirements before running the exercises:

```bash
cd "python module 09"
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ex0/space_station.py
python ex1/alien_contact.py
python ex2/space_crew.py
```

On Windows, activate the environment with `.venv\Scripts\activate` instead.
