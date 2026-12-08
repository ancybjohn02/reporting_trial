from main import run
import traceback

def main():

    try:
        run()
    except Exception:
        print("\nAn error occurred:")
        traceback.print_exc()

if __name__ == "__main__":
    main()
