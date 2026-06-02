import hashlib
import json
import shutil
import os


SERVER="../tuf-server"


METADATA=SERVER+"/metadata/targets.json"


TARGET=SERVER+"/targets/weather-clock-v1.0.zip"


DOWNLOAD="downloaded-weather-clock.zip"



# ------------------------
# Load trusted metadata
# ------------------------

print("[+] Reading TUF targets metadata")


with open(METADATA,"r") as f:

    metadata=json.load(f)



trusted_info = metadata["signed"]["targets"]["weather-clock-v1.0.zip"]



trusted_hash = trusted_info["hashes"]["sha256"]



print("[+] Trusted hash:")

print(trusted_hash)




# ------------------------
# Download Simulation
# ------------------------

print("\n[+] Downloading update")


shutil.copy(

    TARGET,

    DOWNLOAD

)



# ------------------------
# Calculate downloaded hash
# ------------------------


def calculate_hash(filename):

    sha256=hashlib.sha256()


    with open(filename,"rb") as f:


        while chunk:=f.read(4096):

            sha256.update(chunk)


    return sha256.hexdigest()




download_hash=calculate_hash(DOWNLOAD)



print("\n[+] Downloaded file hash:")

print(download_hash)




# ------------------------
# Verification
# ------------------------


if download_hash==trusted_hash:


    print("\n===================")

    print("UPDATE VERIFIED")

    print("SAFE TO INSTALL")

    print("===================")



else:


    print("\n===================")

    print("WARNING")

    print("FILE MODIFIED")

    print("REJECT UPDATE")

    print("===================")
