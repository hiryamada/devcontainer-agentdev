from azure.identity import DefaultAzureCredential


def main() -> None:
    credential = DefaultAzureCredential()
    print(credential)

if __name__ == "__main__":
    main()