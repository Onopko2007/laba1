def non_empty(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if isinstance(result, list):
            return [x for x in result if x not in ("", None)]
        return result
    return wrapper
@non_empty
def get_pages():
    return ['chapter1', '', 'contents', '', 'line1', None]
if __name__ == "__main__":
    print(get_pages()) 
