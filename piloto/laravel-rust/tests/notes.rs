use app::models::{Note, User};
use laravel::model::create;
use laravel::testing::prelude::*;

#[laravel::test]
async fn authenticated_user_creates_a_valid_note(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;

    app.post("/api/notes")
        .acting_as(&user)
        .json(json!({ "title": "Comprar leite" }))
        .await
        .assert_created()
        .assert_json_path("title", "Comprar leite")
        .assert_json_path("user_id", user.id);

    app.assert_database_has(
        "notes",
        json!({
            "user_id": user.id,
            "title": "Comprar leite",
        }),
    )
    .await;

    Ok(())
}

#[laravel::test]
async fn empty_title_fails_validation(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;

    app.post("/api/notes")
        .acting_as(&user)
        .json(json!({ "title": "" }))
        .await
        .assert_unprocessable()
        .assert_invalid(&["title"]);

    Ok(())
}

#[laravel::test]
async fn index_lists_only_the_authenticated_users_notes(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let other = User::factory().create().await?;

    create!(Note::factory().for_(Note::user, &user) {
        title: "Minha nota",
    })
    .await?;
    create!(Note::factory().for_(Note::user, &other) {
        title: "Nota alheia",
    })
    .await?;

    app.get("/api/notes")
        .acting_as(&user)
        .header("accept", "application/json")
        .await
        .assert_ok()
        .assert_json_count(1)
        .assert_json_path("0.title", "Minha nota")
        .assert_json_missing(json!({ "title": "Nota alheia" }));

    Ok(())
}

#[laravel::test]
async fn user_cannot_view_another_users_note(app: Application) -> laravel::Result<()> {
    let owner = User::factory().create().await?;
    let other = User::factory().create().await?;
    let note = Note::factory()
        .for_(Note::user, &owner)
        .create()
        .await?;

    app.get(format!("/api/notes/{}", note.id))
        .acting_as(&other)
        .header("accept", "application/json")
        .await
        .assert_not_found();

    Ok(())
}

#[laravel::test]
async fn guests_cannot_access_notes(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let note = Note::factory()
        .for_(Note::user, &user)
        .create()
        .await?;

    app.get("/api/notes")
        .header("accept", "application/json")
        .await
        .assert_unauthorized();

    app.post("/api/notes")
        .json(json!({ "title": "Sem login" }))
        .await
        .assert_unauthorized();

    app.get(format!("/api/notes/{}", note.id))
        .header("accept", "application/json")
        .await
        .assert_unauthorized();

    Ok(())
}
