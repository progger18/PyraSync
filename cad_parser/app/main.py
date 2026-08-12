import os
import sys

from parser.dxf_reader import read_dxf_file

def main():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    dxf_path = os.path.join(current_dir, '..', 'examples', 'test1.dxf')

    dxf_path = os.path.normpath(dxf_path)

    if os.path.exists(dxf_path):
        read_dxf_file(dxf_path)
    else:
        print(f"Файл не найден по пути: {dxf_path}")

if __name__ == "__main__":
    main()