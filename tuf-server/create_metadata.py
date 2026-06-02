import os
import json
import hashlib
import time


TARGET_FILE = "targets/weather-clock-v1.0.zip"


def file_hash(path):

    sha256 = hashlib.sha256()

    with open(path,"rb") as f:

        while chunk := f.read(4096):
            sha256.update(chunk)

    return sha256.hexdigest()



hash_value = file_hash(TARGET_FILE)

size = os.path.getsize(TARGET_FILE)



# -----------------------
# targets.json
# -----------------------


targets = {

    "signed":{

        "_type":"targets",

        "version":1,

        "targets":{

            "weather-clock-v1.0.zip":{

                "length":size,

                "hashes":{

                    "sha256":hash_value
                }

            }

        }

    }

}


# -----------------------
# root.json
# -----------------------


root={

"signed":{

"_type":"root",

"version":1,

"roles":[

"root",
"targets",
"snapshot",
"timestamp"

]

}

}



# -----------------------
# snapshot.json
# -----------------------


snapshot={

"signed":{

"_type":"snapshot",

"version":1,

"meta":{

"targets.json":{

"version":1

}

}

}

}


# -----------------------
# timestamp.json
# -----------------------


timestamp={

"signed":{

"_type":"timestamp",

"version":1,

"expires":time.ctime(),

"snapshot.json":{

"version":1

}

}

}



files={

"metadata/root.json":root,

"metadata/targets.json":targets,

"metadata/snapshot.json":snapshot,

"metadata/timestamp.json":timestamp

}



for name,data in files.items():

    with open(name,"w") as f:

        json.dump(data,f,indent=4)



print("TUF metadata created")
print("Target SHA256:")
print(hash_value)
