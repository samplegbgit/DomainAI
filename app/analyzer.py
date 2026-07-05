from urllib.parse import urlparse

def analyze_domains(data):

    extensions = {}

    print("\n----- Domain Report -----\n")

    for row in data:

        url = row[0]

        domain = urlparse(url).netloc

        ext = domain.split(".")[-1]

        print("Website :", url)
        print("Domain  :", domain)
        print("Extension:", ext)
        print()

        extensions[ext] = extensions.get(ext, 0) + 1

    print("----- Summary -----")

    print("Total Websites:", len(data))

    print("\nExtension Counts:")

    for ext, count in extensions.items():
        print(f".{ext}: {count}")