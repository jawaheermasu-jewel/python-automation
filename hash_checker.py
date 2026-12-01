import hashlib

def hash_file(path):
    md5 = hashlib.md5()
    sha256 = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            md5.update(chunk)
            sha256.update(chunk)
    return md5.hexdigest(), sha256.hexdigest()

path = input("Enter the file path: ")
md5, sha256 = hash_file(path)
print("MD5:   ", md5)
print("SHA256:", sha256)
