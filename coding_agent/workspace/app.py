"""A small FastAPI application for managing an in-memory todo list."""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Todo API")

todos: list[Todo] = []
_next_todo_id = 1


class Todo(BaseModel):
    """A todo returned by the API."""

    id: int
    title: str
    description: str
    completed: bool = False


class TodoCreate(BaseModel):
    """Fields accepted when creating a todo."""

    title: str = Field(min_length=1)
    description: str
    completed: bool = False


class TodoUpdate(BaseModel):
    """Fields accepted when updating a todo; omitted fields remain unchanged."""

    title: str | None = Field(default=None, min_length=1)
    description: str | None = None
    completed: bool | None = None


def reset_todos() -> None:
    """Clear all todos and restart ID assignment.

    This is primarily useful for tests, which need isolated data for each test.
    """

    global _next_todo_id
    todos.clear()
    _next_todo_id = 1


def _find_todo(todo_id: int) -> Todo:
    """Return a todo by ID or raise a 404 HTTP error."""

    for todo in todos:
        if todo.id == todo_id:
            return todo
    raise HTTPException(status_code=404, detail="Todo not found")


@app.post("/todos", response_model=Todo)
def create_todo(payload: TodoCreate) -> Todo:
    """Create and return a new todo."""

    global _next_todo_id
    todo = Todo(
        id=_next_todo_id,
        title=payload.title,
        description=payload.description,
        completed=payload.completed,
    )
    _next_todo_id += 1
    todos.append(todo)
    return todo


@app.get("/todos", response_model=list[Todo])
def list_todos() -> list[Todo]:
    """Return all todos."""

    return todos


@app.get("/todos/{todo_id}", response_model=Todo)
def get_todo(todo_id: int) -> Todo:
    """Return one todo by ID."""

    return _find_todo(todo_id)


@app.put("/todos/{todo_id}", response_model=Todo)
@app.patch("/todos/{todo_id}", response_model=Todo)
def update_todo(todo_id: int, payload: TodoUpdate) -> Todo:
    """Update the supplied fields on a todo and return the updated todo."""

    todo = _find_todo(todo_id)
    updates = payload.model_dump(exclude_unset=True)
    if any(value is None for value in updates.values()):
        raise HTTPException(status_code=422, detail="Todo fields cannot be null")

    for field, value in updates.items():
        setattr(todo, field, value)
    return todo


@app.delete("/todos/{todo_id}", response_model=Todo)
def delete_todo(todo_id: int) -> Todo:
    """Delete and return a todo by ID."""

    todo = _find_todo(todo_id)
    todos.remove(todo)
    return todo
