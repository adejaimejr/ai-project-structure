use laravel::auth::Authenticate;
use laravel::http::middleware::PreventRequestForgery;
use laravel::prelude::*;
use laravel::routing::resource;

use crate::http::handlers::{notes, welcome};

pub fn routes(route: &mut Router) {
    route.get("/", welcome::show);

    route.middleware(Authenticate).group(|route| {
        resource!(notes);
    });

    route
        .fallback(async || laravel::abort(404))
        .without_middleware::<PreventRequestForgery>();
}
