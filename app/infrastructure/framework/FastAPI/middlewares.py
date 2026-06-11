from starlette.middleware.cors import CORSMiddleware

def setup_middlewares(app):
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # You can restrict origins as needed
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
