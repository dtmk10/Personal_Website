document.addEventListener("DOMContentLoaded", () => {
    const topic1 = document.getElementById("topic1")
    const topic2 = document.getElementById("topic2")
    const topic3 = document.getElementById("topic3")

    const label1 = document.getElementById("label1")
    const label2 = document.getElementById("label2")
    const label3 = document.getElementById("label3")

    topic2.style.display = "none"
    topic3.style.display = "none"

    label1.addEventListener("click", () => {
        label1.classList.add("borderHighlight")
        label2.classList.remove("borderHighlight")
        label3.classList.remove("borderHighlight")

        topic1.style.display = "flex"
        topic2.style.display = "none"
        topic3.style.display = "none"
    })

    label2.addEventListener("click", () => {
        label1.classList.remove("borderHighlight")
        label2.classList.add("borderHighlight")
        label3.classList.remove("borderHighlight")

        topic1.style.display = "none"
        topic2.style.display = "flex"
        topic3.style.display = "none"
    })

    label3.addEventListener("click", () => {
        label1.classList.remove("borderHighlight")
        label2.classList.remove("borderHighlight")
        label3.classList.add("borderHighlight")

        topic1.style.display = "none"
        topic2.style.display = "none"
        topic3.style.display = "flex"
    })
})