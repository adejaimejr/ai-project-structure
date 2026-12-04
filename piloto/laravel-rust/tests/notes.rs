use app::models::{Note, User};
use laravel::testing::prelude::*;

#[laravel::test]
async fn users_can_create_a_note(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;

    app.post("/notes")
        .acting_as(&user)
        .json(json!({ "title": "Buy milk" }))
        .await
        .assert_created();

    app.assert_database_has("notes", json!({ "user_id": user.id, "title": "Buy milk" }))
        .await;

    Ok(())
}

#[laravel::test]
async fn a_note_needs_a_title_of_at_most_100_characters(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;

    app.post("/notes")
        .acting_as(&user)
        .json(json!({ "title": "" }))
        .await
        .assert_unprocessable()
        .assert_invalid(&["title"]);

    app.post("/notes")
        .acting_as(&user)
        .json(json!({ "title": "a".repeat(101) }))
        .await
        .assert_invalid(&["title"]);

    app.assert_database_count("notes", 0).await;

    Ok(())
}

#[laravel::test]
async fn users_only_list_their_own_notes(app: Application) -> laravel::Result<()> {
    let user = User::factory().create().await?;
    let other = User::factory().create().await?;
    Note::factory().for_(Note::user, &user).count(2).create().await?;
    Note::factory().for_(Note::user, &other).create().await?;

    app.get("/notes")
        .acting_as(&user)
        .json(json!({}))
        .await
        .assert_ok()
        .assert_json_count_at("", 2);

    Ok(())
}

#[laravel::test]
async fn users_cannot_see_another_users_note(app: Application) -> laravel::Result<()> {
    let owner = User::factory().create().await?;
    let intruder = User::factory().create().await?;
    let note = Note::factory().for_(Note::user, &owner).create().await?;
    let url = format!("/notes/{}", note.id);

    app.get(&url).acting_as(&owner).await.assert_ok();
    app.get(&url).acting_as(&intruder).await.assert_not_found();

    Ok(())
}

#[laravel::test]
async fn guests_cannot_access_notes(app: Application) -> laravel::Result<()> {
    let note = Note::factory().create().await?;

    app.get("/notes").json(json!({})).await.assert_unauthorized();
    app.get(&format!("/notes/{}", note.id)).json(json!({})).await.assert_unauthorized();
    app.post("/notes")
        .json(json!({ "title": "x" }))
        .await
        .assert_unauthorized();

    Ok(())
}
