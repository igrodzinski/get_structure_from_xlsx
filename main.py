import pandas as pd
import json

def get_type_structure(val):
    # Próba parsowania JSON (jeśli to string wyglądający na obiekt lub tablicę)
    if isinstance(val, str):
        val_stripped = val.strip()
        if (val_stripped.startswith('{') and val_stripped.endswith('}')) or \
           (val_stripped.startswith('[') and val_stripped.endswith(']')):
            try:
                val = json.loads(val_stripped)
            except json.JSONDecodeError:
                pass

    # Rekurencyjne budowanie samej struktury bez wartości
    if isinstance(val, dict):
        return {k: get_type_structure(v) for k, v in val.items()}
    elif isinstance(val, list):
        # Zakładamy, że elementy w tablicy mają tę samą strukturę, bierzemy pierwszy
        return [get_type_structure(val[0])] if len(val) > 0 else []
    elif pd.isna(val):
        return "null"
    else:
        return type(val).__name__

def extract_schema_from_excel(file_path):
    # Wczytanie tylko 1 wiersza z wartościami (+ nagłówki)
    df = pd.read_excel(file_path, nrows=1)
    
    schema = {}
    for col in df.columns:
        first_val = df[col].iloc[0] if not df.empty else None
        schema[col] = get_type_structure(first_val)
        
    return schema

# --- UŻYCIE ---
if __name__ == "__main__":
    # Zmień 'nazwa_pliku.xlsx' na ścieżkę do Twojego pliku
    wynik = extract_schema_from_excel('nazwa_pliku.xlsx')
    
    # Wyświetlenie ładnie sformatowanej struktury
    print(json.dumps(wynik, indent=4, ensure_ascii=False))
