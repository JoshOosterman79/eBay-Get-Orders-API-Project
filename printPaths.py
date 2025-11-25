
 
def printPaths(data, seen=None, path=""):

    if seen is None:
        seen = set()
    
    if isinstance(data, dict):
        for key, value in data.items():
            full_path = f"{path}.{key}" if path else key
            if full_path not in seen:
                print(full_path)
                seen.add(full_path)
            printPaths(value, seen, full_path)
            
    elif isinstance(data, list):
        if all(isinstance(item, dict) for item in data):
            full_path = f"{path}[] <-- List"
        if full_path not in seen:
            print(full_path)
            seen.add(full_path)
            if data:
                printPaths(data[0], seen, path)
    
            



