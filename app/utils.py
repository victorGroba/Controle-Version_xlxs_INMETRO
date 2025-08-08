import hashlib
from openpyxl import load_workbook

def hash_file(path):
    hasher = hashlib.sha256()
    with open(path, 'rb') as f:
        buf = f.read()
        hasher.update(buf)
    return hasher.hexdigest()

def compare_excel(path_old, path_new):
    wb_old = load_workbook(path_old)
    wb_new = load_workbook(path_new)

    diffs = []
    for sheet_name in wb_old.sheetnames:
        if sheet_name not in wb_new.sheetnames:
            diffs.append(f'Sheet {sheet_name} foi removida')
            continue
        ws_old = wb_old[sheet_name]
        ws_new = wb_new[sheet_name]

        max_row = max(ws_old.max_row, ws_new.max_row)
        max_col = max(ws_old.max_column, ws_new.max_column)

        for row in range(1, max_row+1):
            for col in range(1, max_col+1):
                old_value = ws_old.cell(row, col).value
                new_value = ws_new.cell(row, col).value
                if old_value != new_value:
                    diffs.append(f'[{sheet_name}] Célula ({row},{col}): "{old_value}" -> "{new_value}"')

    return diffs
