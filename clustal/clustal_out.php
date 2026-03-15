<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,100..900;1,100..900&display=swap" rel="stylesheet">
    <link rel="stylesheet" href="static/clustal_styles.css">
    <link rel="icon" type="image/png" href="../asset/leaf.png">
    <title>Clustal Output</title>
</head>
<body>
    <main>
    <div class="title">Clustal Omega Result</div>
    <section class="formatOptions" id="formatOptions">
        <button id="idsNextTo">Ids Next To</button>
        <button id="idsOnTop">Ids On Top</button>
        <button id="idsBefore">Ids Before</button>
    </section>
    <section class="rawOptions">
        <div name="select_Options">
            <div class="viewToggle" id="viewToggle">
            <label>
                <input type="radio" name="viewMode" value="web" checked> Web
            </label>
            <label>
                <input type="radio" name="viewMode" value="raw"> <?php echo htmlspecialchars($out_type); ?>
            </div>
        </div>
    </section>
    <div id="webView" class="webView">
    <?php foreach ($alignment_string as $item): ?>
    <div class="msa">
        <div class="name_seq">
            <?php echo htmlspecialchars($item['id']); ?>
        </div>
        <div class="seq">
            <?php echo htmlspecialchars($item['seq']); ?>
        </div>
    </div>
    <?php endforeach; ?>
    </div>
    <pre id="rawView" class="rawView"> <?php echo htmlspecialchars($alignment); ?> </pre>
        <button 
            type="button" 
            id="download" 
            class="download">
            Download
        </button>
    </main>
    <script src="static/clustal_view.js" defer></script>
</body>
</html>