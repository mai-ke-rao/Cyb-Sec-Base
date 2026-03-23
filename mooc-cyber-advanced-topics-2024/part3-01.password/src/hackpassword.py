import sys
import hashlib
import base64

def test_password(passhash, candidates):
    # Split the passhash into its components
    _, salt_b64, hash_b64 = passhash.split('$')

    # Decode the salt and hash from base64
    salt = base64.b64decode(salt_b64)
    original_hash = base64.b64decode(hash_b64)

    # Iterate through each candidate
    for candidate in candidates:
        # Combine the salt and candidate, and hash it with SHA-384
        combined = salt + candidate.encode('utf-8')
        candidate_hash = hashlib.sha384(combined).digest()

        # Compare the resulting hash with the original hash
        if candidate_hash == original_hash:
            return candidate  # Found the matching password

    return None  # No match found


def main(argv):
    passhash = argv[1]
    print('Given hash:', passhash)
    fname = argv[2]
    candidates = [p.strip() for p in open(fname)]
    print(test_password(passhash, candidates))


# This makes sure the main function is not called immediately
# when TMC imports this module
if __name__ == "__main__":
    if len(sys.argv) != 3:
        print('usage: python %s hash filename' % sys.argv[0])
    else:
        main(sys.argv)
