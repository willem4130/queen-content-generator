from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from ..models.template import PostCategory, PostTemplate
from ..schemas.template import PostCategoryCreate, PostTemplateCreate


class TemplateService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all_categories(self) -> list[PostCategory]:
        result = await self.db.execute(select(PostCategory))
        return list(result.scalars().all())

    async def create_category(self, category_data: PostCategoryCreate) -> PostCategory:
        # Check if category with same name already exists
        existing_result = await self.db.execute(
            select(PostCategory).where(PostCategory.name == category_data.name)
        )
        existing_category = existing_result.scalar_one_or_none()

        if existing_category:
            return existing_category

        category = PostCategory(**category_data.model_dump())
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        return category

    async def get_all_templates(
        self, category_id: int | None = None
    ) -> list[PostTemplate]:
        query = select(PostTemplate)
        if category_id:
            query = query.where(PostTemplate.category_id == category_id)

        result = await self.db.execute(query)
        return list(result.scalars().all())

    async def get_template(self, template_id: int) -> PostTemplate | None:
        result = await self.db.execute(
            select(PostTemplate).where(PostTemplate.id == template_id)
        )
        return result.scalar_one_or_none()

    async def create_template(self, template_data: PostTemplateCreate) -> PostTemplate:
        template = PostTemplate(**template_data.model_dump())
        self.db.add(template)
        await self.db.commit()
        await self.db.refresh(template)
        return template

    async def delete_template(self, template_id: int) -> bool:
        template = await self.get_template(template_id)
        if not template:
            return False

        await self.db.delete(template)
        await self.db.commit()
        return True
