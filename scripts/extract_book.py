try:
    from scripts.book_pipeline import main
except ModuleNotFoundError:
    from book_pipeline import main


if __name__ == "__main__":
    main()
