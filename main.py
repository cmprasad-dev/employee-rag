def demo_function():
    print("This is a demo function from awsrag.")


def staging_function():
    print("This is a staging function from awsrag. new change in staging")

# It is updated by RAG Member 1
def rag_member_function():
    print("This is a function added by RAG Member 1.")
    
def main():
    print("Hello from awsrag!")
    demo_function()
    staging_function()


if __name__ == "__main__":
    main()
