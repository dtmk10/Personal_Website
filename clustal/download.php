<?php
session_start();

$filepath = $_SESSION['outFile'] ?? null;
$out_type = $_SESSION['outType'] ?? 'txt';

if ($filepath && file_exists($filepath)) {
    // Set HTTP headers to force a download
    header('Content-Description: File Transfer');
    header('Content-Type: application/octet-stream');
    
    $download_name = 'clustalo_results.' . $out_type;
    header('Content-Disposition: attachment; filename="' . $download_name . '"');
    
    header('Expires: 0');
    header('Cache-Control: must-revalidate');
    header('Pragma: public');
    header('Content-Length: ' . filesize($filepath));
    
    // Stream the file and exit
    readfile($filepath);
    exit;
} else {
    die("Error: File expired or not found. Please run the alignment again.");
}
?>