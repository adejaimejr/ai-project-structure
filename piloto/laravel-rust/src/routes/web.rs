use laravel::auth::Authenticate;
use laravel::http::middleware::PreventRequestForgery;
use laravel::prelude::*;

use crate::http::handlers::notes;
use crate::http::handlers::welcome;

pub fn routes(route: &mut Router) {
    route.get("/", welcome::show);

    route.prefix("/api").middleware(Authenticate).group(|route| {
        route.get("/notes", notes::index);
        route.post("/notes", notes::store);
        route.get("/notes/{note}", notes::show);
    });

    route
        .fallback(async || laravel::abort(404))
        .without_middleware::<PreventRequestForgery>();
}
