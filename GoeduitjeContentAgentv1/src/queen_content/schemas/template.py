from pydantic import BaseModel


class PostCategoryBase(BaseModel):
    name: str
    description: str | None = None
    parameters: dict | None = None


class PostCategoryCreate(PostCategoryBase):
    pass


class PostCategoryResponse(PostCategoryBase):
    id: int

    class Config:
        from_attributes = True


class PostTemplateBase(BaseModel):
    name: str
    framework: dict
    parameters: dict
    example_posts: dict | None = None


class PostTemplateCreate(PostTemplateBase):
    category_id: int


class PostTemplateResponse(PostTemplateBase):
    id: int
    category_id: int

    class Config:
        from_attributes = True
