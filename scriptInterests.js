document.addEventListener("DOMContentLoaded", () => {
    const topic1 = document.getElementById("topic1")
    const topic2 = document.getElementById("topic2")
    const topic3 = document.getElementById("topic3")

    const interests = document.getElementById("interests")

    const label1 = document.getElementById("label1")
    const label2 = document.getElementById("label2")
    const label3 = document.getElementById("label3")

    const forTech = document.getElementById("forTech")
    const forMemories = document.getElementById("forMemories")
    const forCommunity = document.getElementById("forCommunity")

    function labe1_func() {
        label1.classList.add("borderHighlight")
        label2.classList.remove("borderHighlight")
        label3.classList.remove("borderHighlight")

        topic1.style.display = "flex"
        topic2.style.display = "none"
        topic3.style.display = "none"
    }

    function labe2_func() {
        label1.classList.remove("borderHighlight")
        label2.classList.add("borderHighlight")
        label3.classList.remove("borderHighlight")

        topic1.style.display = "none"
        topic2.style.display = "flex"
        topic3.style.display = "none"
    }
    function labe3_func() {
        label1.classList.remove("borderHighlight")
        label2.classList.remove("borderHighlight")
        label3.classList.add("borderHighlight")

        topic1.style.display = "none"
        topic2.style.display = "none"
        topic3.style.display = "flex"
    }

    forTech.addEventListener("click", () => {
        labe1_func()
        interests.scrollIntoView({behavior: "smooth"})
    })
    forMemories.addEventListener("click",  () => {
        labe2_func()
        interests.scrollIntoView({behavior: "smooth"})
    })
    forCommunity.addEventListener("click", () => {
        labe3_func()
        interests.scrollIntoView({behavior: "smooth"})
    })

    topic2.style.display = "none"
    topic3.style.display = "none"

    label1.addEventListener("click", labe1_func)

    label2.addEventListener("click", labe2_func)

    label3.addEventListener("click", labe3_func)
})