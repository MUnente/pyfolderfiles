import os

try:
    root_path = "c://"

    relative_path_inputed = input("Informe a pasta na qual contém os arquivos que serão modificados (partindo do diretório raíz do sistema): ")
    full_directory = root_path + relative_path_inputed
    folder = os.listdir(full_directory)

    if (full_directory[len(full_directory) - 1 : len(full_directory)] != "/"):
        full_directory = full_directory + "/"

    for file in folder:
        new_full_file_name = full_directory + file + ".jpg"
        os.rename(full_directory + file, new_full_file_name)
    
    print("Arquivos modificados\n", os.listdir(full_directory))
except ValueError as v_error:
    print("Ocorreu um erro:", v_error.strerror)
except FileNotFoundError as fnf_error:
    print("Ocorreu um erro:", fnf_error.strerror)
