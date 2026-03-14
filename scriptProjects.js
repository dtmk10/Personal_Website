document.addEventListener("DOMContentLoaded", () => {
    const dbModel = document.getElementById("dbModel")

    dbModel.style.viewTransitionName = `grid-card-${dbModel.id}`

    dbModel.addEventListener("click", () => {

        if (!document.startViewTransition){
            dbModel.classList.toggle("expanded")

            if (dbModel.classList.contains("expanded")){
                    imageLink.src = "asset/db.png"
                }
                else{
                    imageLink.src = "asset/Projects/database.png"
                   
                }
        }
        else{
            document.startViewTransition(() => {
                dbModel.classList.toggle("expanded")
                //Get child by navigating to it
                const imageLink = dbModel.children[0].children[2].children[0]

                if (dbModel.classList.contains("expanded")){
                    imageLink.src = "asset/db.png"
                }
                else{
                    imageLink.src = "asset/Projects/database.png"
                   
                }
            })
        }
    })
})