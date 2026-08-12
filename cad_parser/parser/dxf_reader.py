import ezdxf

from collections import Counter

def read_dxf_file(file_path: str):

    try:
        doc = ezdxf.readfile(file_path)
        msp = doc.modelspace()

        print(f"--- Чтение файла: {file_path}")

        entity_types = []

        for entity in msp:
            entity_types.append(entity.dxftype())

        entities_counter = Counter(entity_types)

        print("\n[СПИСОК ВСЕХ СУЩНОСТЕЙ]:")
        if not entities_counter:
            print(f"Чертеж {file_path} пуст")
        for ent_type, count in entities_counter.items():
            print(f" - {ent_type} : {count} шт.")
        print("-" * 40 + "\n")

        lines = msp.query('LINE')
        print(f"Детальный вывод для ЛИНИЙ (найдено: {len(lines)}):")
        for line in lines:
            start = line.dxf.start
            end = line.dxf.end
            print(f"Линия: старт {start} -> конец {end}")

    except IOError:
        print("Ошибка: не удалось открыть или прочитать файл")

    except ezdxf.DXFStructureError:
        print(f"Некорректная структура .dxf файла")