document.addEventListener("DOMContentLoaded", () => {
    const clustalLink = document.getElementById("clustal")
    const sciLogLink = document.getElementById("SciLog")

    //NavList
    const navIndex = document.getElementById("navIndex")
    const navAbout = document.getElementById("navAbout")
    const navCurse = document.getElementById("navCurse")
    const navContact = document.getElementById("navContact")
    const navSciLog = document.getElementById("navSciLog")

    //Sections
    const hero = document.getElementById("hero")
    const who = document.getElementById("who")
    const project = document.getElementById("project")
    const interests = document.getElementById("interests")

    // ContactLinks
    const linkedIn = document.getElementById("linkedIn")
    const gitHub = document.getElementById("gitHub")
    const gmail = document.getElementById("gmail")

    // Avoid index on the link
    const link = window.location.toString()
    if (link.endsWith("index.html")) {
        window.location.href = window.location.href.split("index.html")[0]
    }

    clustalLink.addEventListener("click", () => {
        window.location.href = window.location.href + "clustal"
    })
    sciLogLink.addEventListener("click", () => {
        window.location.href = window.location.href + "SciLog"
    })

    navIndex.addEventListener("click", () => {
        hero.scrollIntoView({"behavior": "smooth"})
    })
    navAbout.addEventListener("click", () => {
        who.scrollIntoView({"behavior": "smooth"})
    })
    navCurse.addEventListener("click", () => {
        interests.scrollIntoView({"behavior": "smooth"})
    })
    navContact.addEventListener("click", () => {
        project.scrollIntoView({"behavior": "smooth"})
    })
    navSciLog.addEventListener("click", () => {
        
    })
    linkedIn.addEventListener("click", () => {
        window.open("https://www.linkedin.com/in/d-maquieira/")
    })
    gitHub.addEventListener("click", () => {
        window.open("https://github.com/dtmk10")
    })
    gmail.addEventListener("click", () => {

        const receiving = "dgmavida@gmail.com"
        const gmailUrl = 'https://mail.google.com/mail/?view=cm&fs=1&to=' + encodeURIComponent(receiving) + '&su=&body='

        window.open(gmailUrl, '_blank')
    })
})