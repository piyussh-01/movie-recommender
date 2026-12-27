const $ = (id) => document.getElementById(id);

async function api(url, options) {
    const res = await fetch(url, options);
    if (!res.ok) throw new Error(`Request failed (${res.status}). Check the Flask terminal.`);
    return res.json();
}

function showError(err) {
    $("error").textContent = err.message;
    $("error").hidden = false;
}

function element(tag, text, className) {
    const el = document.createElement(tag);
    if (text) el.textContent = text;
    if (className) el.className = className;
    return el;
}

function card(movie) {
    const box = element("article", "", "card");
    box.append(
        element("h3", movie.title),
        element("small", `${movie.year} • ${movie.director}`),
        element("small", movie.genres.join(", "))
    );

    const stars = element("div", "", "stars");
    for (let i = 1; i <= 5; i++) {
        const star = element("button", "★", i <= movie.stars ? "on" : "");
        star.setAttribute("aria-label", `Rate ${i} stars`);
        star.onclick = () => rate(movie.id, i).catch(showError);
        stars.append(star);
    }

    const btn = element("button", "Find similar", "similar-btn");
    btn.onclick = () => showSimilar(movie).catch(showError);
    box.append(stars, btn);
    return box;
}

function render(containerId, movies, emptyText) {
    const items = movies.length ? movies.map(card) : [element("p", emptyText)];
    $(containerId).replaceChildren(...items);
}

async function loadMovies() {
    const params = new URLSearchParams({ search: $("search").value, genre: $("genre").value });
    render("movies", await api(`/api/movies?${params}`), "No movies found.");
}

async function loadForYou() {
    render("for-you", await api("/api/recommendations"), "Give 4 or 5 stars to a movie you like.");
}

let selected = null;

async function showSimilar(movie, scroll = true) {
    selected = movie;
    render("similar", await api(`/api/movies/${movie.id}/similar`), "Nothing similar yet.");
    $("similar-title").textContent = `Because you picked ${movie.title}`;
    $("similar-section").hidden = false;
    if (scroll) $("similar-section").scrollIntoView({ behavior: "smooth" });
}

async function rate(movieId, stars) {
    await api("/api/ratings", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ movie_id: movieId, stars }),
    });
    await Promise.all([loadMovies(), loadForYou()]);
    if (selected) await showSimilar(selected, false);
}

async function start() {
    for (const name of await api("/api/genres")) $("genre").append(new Option(name, name));
    await Promise.all([loadMovies(), loadForYou()]);
}

$("search").addEventListener("input", () => loadMovies().catch(showError));
$("genre").addEventListener("change", () => loadMovies().catch(showError));
start().catch(showError);
