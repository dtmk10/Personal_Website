document.addEventListener("DOMContentLoaded", () => {
    
    
    // Layout buttons
    const idsNextTo = document.getElementById("idsNextTo")
    const idsOnTop = document.getElementById("idsOnTop")
    const idsBefore = document.getElementById("idsBefore")

    // Format View Options
    const webView = document.getElementById('webView');
    const rawView = document.getElementById('rawView');
    const formatOptions = document.getElementById('formatOptions');

    const radios = document.querySelectorAll('input[name="viewMode"]');

    const download = document.getElementById("download")

    radios.forEach(radio => {
        radio.addEventListener('change', (event) => {
            if (event.target.value === "web"){
                webView.style.display = "block"
                formatOptions.style.display = "block"
                rawView.style.display = "none"
            } else {
                webView.style.display = "none"
                formatOptions.style.display = "none"
                rawView.style.display = "block"
            }
        })
    })

    //Charge the view nextTo by default
    webView.className = "layout-next-to"
    idsNextTo.classList.add("active")
    idsOnTop.classList.remove("active")
    idsBefore.classList.remove("active")

    idsNextTo.addEventListener("click", () =>{
        webView.className = "layout-next-to"
        idsNextTo.classList.add("active")
        idsOnTop.classList.remove("active")
        idsBefore.classList.remove("active")
    })

    idsOnTop.addEventListener('click', () => {
        webView.className = 'layout-on-top';
        idsNextTo.classList.remove("active")
        idsOnTop.classList.add("active")
        idsBefore.classList.remove("active")
    });

    idsBefore.addEventListener('click', () => {
        webView.className = 'layout-grouped';
        idsNextTo.classList.remove("active")
        idsOnTop.classList.remove("active")
        idsBefore.classList.add("active")
    })

    download.addEventListener("click", () => {
        window.location.href = "clustalo/download"
    })
})