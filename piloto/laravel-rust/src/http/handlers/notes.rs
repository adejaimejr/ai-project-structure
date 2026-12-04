use laravel::http::Created;
use laravel::model::create;
use laravel::prelude::*;

use crate::models::{Note, NotePolicy, User};

#[laravel::input(fills = Note)]
#[validate(authenticated)]
pub struct StoreNote {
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

pub async fn store(
    Authenticated(user): Authenticated<User>,
    Valid(input): Valid<StoreNote>,
) -> laravel::Result<Created<Note>> {
    let note = create!(Note { user: &user, ..input }).await?;

    Ok(Created(note))
}

pub async fn show(
    Authenticated(user): Authenticated<User>,
    note: Note,
) -> laravel::Result<Json<Note>> {
    user.authorize(NotePolicy::view, &note).await?;

    Ok(Json(note))
}
