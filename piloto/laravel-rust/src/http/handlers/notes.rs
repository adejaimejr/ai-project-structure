use laravel::model::create;
use laravel::prelude::*;

use crate::models::{Note, NotePolicy, User};

#[laravel::input(fills = Note)]
#[validate(authenticated)]
pub struct NewNote {
    #[validate(required, max_length(100))]
    pub title: String,
}

pub async fn index(Authenticated(user): Authenticated<User>) -> laravel::Result<Json<Vec<Note>>> {
    let notes = Note::query()
        .filter(Note::user_id.eq(user.id))
        .order_by(Note::id.desc())
        .get()
        .await?;

    Ok(Json(notes))
}

pub async fn show(Authenticated(user): Authenticated<User>, note: Note) -> laravel::Result<Json<Note>> {
    user.authorize(NotePolicy::view, &note).await?;

    Ok(Json(note))
}

pub async fn store(
    Authenticated(user): Authenticated<User>,
    Valid(input): Valid<NewNote>,
) -> laravel::Result<(StatusCode, Json<Note>)> {
    let note = create!(Note { user_id: user.id, ..input }).await?;

    Ok((StatusCode::CREATED, Json(note)))
}
