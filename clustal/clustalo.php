<?php
session_start();

// From the index.html
$out_type = $_POST["outOption"] ?? "fasta";
$input_text = "";
$python_path = "/home/u301748/miniconda3/bin/python3";
$script_path = '/home/u301748/public_html/clustal/clustal_cli.py';

//Where the input came:

if (!empty($_POST["mainInput"])){
    $input_text = trim($_POST["mainInput"]);

} elseif ( isset($_FILES['fileInput']) && $_FILES["fileInput"]["error"] == UPLOAD_ERR_OK) {
    $input_text = file_get_contents($_FILES['fileInput']['tmp_name']);

} else {
    die("No input provide");
}

// Ensuring no overriding
$temp_dir = sys_get_temp_dir();
$input_file = tempnam($temp_dir, "msa_in_"); // What is the sense of this
file_put_contents($input_file, $input_text);

$command = escapeshellcmd($python_path . ' ' . $script_path) . ' ' . escapeshellarg($input_file) . ' ' . escapeshellarg($out_type) . ' 2>&1';

$python_output = shell_exec($command);

$result = json_decode($python_output, true);

if ($result && $result["status"] === "success"){
    //Saving the path
    $_SESSION['outFile'] = $result['outFile'];
    $_SESSION['outType'] = $result['outType'];

    $alignment_string = $result["alignment_string"];
    $alignment = $result["alignment"];
    $out_type = $result["outType"];

    include "clustal_out.php";

} else {
    $error_msg = $result["message"] ?? "unknown Python execution Error";
    die("<pre>DEBUG OUTPUT:\n" . htmlspecialchars($python_output) . "</pre>");
    echo "<h3>Execution Failed</h3>";
    echo "<p>" . htmlspecialchars($error_msg) . "</p>";
}

@unlink($input_file);

?>