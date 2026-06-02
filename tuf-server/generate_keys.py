from securesystemslib.signer import CryptoSigner


roles = [
    "root",
    "targets",
    "snapshot",
    "timestamp"
]


for role in roles:

    signer = CryptoSigner.generate_ed25519()

    with open(f"keys/{role}_key", "wb") as f:
        f.write(
            signer.private_bytes
        )

    print(role,"key generated")


print("All TUF keys created successfully")
