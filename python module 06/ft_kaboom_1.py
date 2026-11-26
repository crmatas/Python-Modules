
if __name__ == "__main__":
    print("=== Kaboom 1 ===")

    print("Access to alchemy/grimoire/darkspellbook.py directly")
    print("-Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION")

    from alchemy.grimoire.dark_spellbook import dark_spell_record
    dark_spell_record("test", "bats, frogs and arsenic")
