import os

_GARBAGE_PATH = 'TEMP_DATA'

_counter = None


def allocate_path(extension):
    global _GARBAGE_PATH, _counter
    os.makedirs(_GARBAGE_PATH, exist_ok=True)

    if _counter is None:
        files = os.listdir(_GARBAGE_PATH)

        if len(files) == 0:
            _counter = -1
        else:
            _counter = max([int(x.split('.')[0]) for x in files]) + 1

    _counter += 1

    return os.path.join(_GARBAGE_PATH, str(_counter) + '.' + extension)


def free(file_path):
    if os.path.exists(file_path):
        os.remove(file_path)

def write_garbage(data, extension):
    path = allocate_path(extension)

    with open(path, 'w') as file:
        file.write(data)

    return path