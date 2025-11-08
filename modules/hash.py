import hashlib

# # unicode string
# text = "Hello, World!"
# print("Orignal text :", text)

# #prints in characters 
# print("Text as list :", list(text))

# # convert to bytes object
# textBytes = text.encode()
# # prints b'Hello, World!
# print("Text Bytes :", textBytes)

# # prints in ASCII values 
# print("Text Bytes as List :", list(textBytes))

# # hashing using sha256 

# hash_object = hashlib.sha256(textBytes)
# hash_digest = hash_object.hexdigest()
# print("SHA256 Hash of :", text, "is : ",hash_digest)

# fuction to genrate hash of a file
def hash_file(file_path):
    # create a sha256 hash object
    hash_object = hashlib.sha256()

    # open the file in binary mode
    with open(file_path, "rb") as f:
        # read and update hash string value in blocks of 4K
        for byte_block in iter(lambda: f.read(4096), b""):
            hash_object.update(byte_block)

    # return the hexadecimal representation of the hash
    return hash_object.hexdigest()

# function to verify integrity of a file
# images can be saved as .svg format and passed as input

def verify_file_integrity(file_path1, file_path2):
    hash1 = hash_file(file_path1)
    hash2 = hash_file(file_path2)
    print("Checking integrity... between files :", file_path1, "and", file_path2)
    if hash1 == hash2:
        return "Files are identical. Integrity verified."
    return "Files differ! Integrity compromised."

if __name__ == "__main__":
    file_path1 = r"venv\sample_files\file1.txt"
    file_path2 = r"venv\sample_files\file2.txt"
    file_path3 = r"venv\sample_files\file3.txt"
    print(f"Hash of the orignal file '{file_path1}' is: {hash_file(file_path1)}")
    print("File1 and File2", verify_file_integrity(file_path1, file_path2))
    print("File1 and File3", verify_file_integrity(file_path1, file_path3))
    