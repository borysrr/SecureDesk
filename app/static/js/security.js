
// SEC-06: CSP-compatible event handling

"use strict";

document.addEventListener("DOMContentLoaded", function () {

    const confirmationForms = document.querySelectorAll(
        "form[data-confirm]"
    );

    confirmationForms.forEach(function (form) {

        form.addEventListener("submit", function (event) {

            const message = form.dataset.confirm;

            if (!window.confirm(message)) {

                event.preventDefault();

            }

        });

    });

});
