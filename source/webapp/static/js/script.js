function updateIcon(button) {
    const icon = button.querySelector("i");

    if (button.dataset.liked === "true") {
        icon.classList.remove("bi-hand-thumbs-up");
        icon.classList.add("bi-hand-thumbs-up-fill");
    } else {
        icon.classList.remove("bi-hand-thumbs-up-fill");
        icon.classList.add("bi-hand-thumbs-up");
    }
}

function onClick(event) {
    event.preventDefault();

    const button = event.currentTarget;
    let method = "POST";
    let newLikedValue = "true";

    if (button.dataset.liked === "true") {
        method = "DELETE";
        newLikedValue = "false";
    }

    const csrfToken = document.querySelector('[name="csrfmiddlewaretoken"]').value;
    const xhr = new XMLHttpRequest();
    xhr.open(method, button.href);
    xhr.setRequestHeader("X-CSRFToken", csrfToken);
    xhr.responseType = "json";

    xhr.onload = function () {
        if (xhr.status === 200 && xhr.response) {
            const likeCount = button.querySelector(".like-count");
            likeCount.textContent = xhr.response.like_counter;
            button.dataset.liked = newLikedValue;
            updateIcon(button);
        }
    };

    xhr.send();
}

document.addEventListener("DOMContentLoaded", function () {
    const isAuthenticated = document.body.dataset.authenticated === "true";

    if (isAuthenticated) {
        const buttons = document.querySelectorAll(".button_press");

        for (let i = 0; i < buttons.length; i++) {
            const button = buttons[i];
            updateIcon(button);
            button.addEventListener("click", onClick);
        }
    }
});
