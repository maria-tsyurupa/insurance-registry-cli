from app import App
from tridy_pro_pojisteni import DatabazePojistencu


def main():
    databaze = DatabazePojistencu()
    app = App(databaze)
    app.spustit()


if __name__ == "__main__":
    main()
