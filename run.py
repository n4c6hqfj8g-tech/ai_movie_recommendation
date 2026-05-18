from app import create_app

app = create_app()

if __name__ == "__main__":
    # debug=True 方便课堂调试；正式部署时可改为 False
    app.run(host="0.0.0.0", port=5000, debug=False)
