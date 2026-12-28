import pytest
from pages.project_page import ProjectPage


@pytest.mark.ui
def test_rename_project(authorized_page):
    proj = ProjectPage(authorized_page)
    proj.rename_project("Проекты", "Новые проекты")
    names = proj.get_names_projects()
    assert "Новые проекты" in names


@pytest.mark.ui
def test_delete_project(authorized_page):
    proj = ProjectPage(authorized_page)
    proj.delete_project("Проекты")
    names = proj.get_names_projects()
    assert "Проекты" not in names
