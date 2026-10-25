from pathlib import Path

file_path = Path('data.txt')

try:
    if(file_path.exists()):
        with open(file_path, 'r') as file:
            data = file.read()
            print("File content:")
            print(data)
    else :
        raise FileNotFoundError        
except FileNotFoundError:
    print("File not found. Please check the file path.")            