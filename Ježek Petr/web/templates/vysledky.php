<?php
ini_set("display_errors", 1);
error_reporting(E_ALL);

// Pripojeni k databazi
require_once __DIR__ . "/../db.php";

// Nacteni vysledku hracu
$sql = 'SELECT u.jmeno, h.score, h.cas, h.vytvoreno
        FROM hra h
        JOIN "user" u ON h.user_id = u.id
        ORDER BY h.score DESC';

// Zpracovani SQL dotazu
$dotaz = $spojeni->prepare($sql);
$dotaz->execute();
$vysledky = $dotaz->fetchAll(PDO::FETCH_ASSOC);

// Nacteni HTML sablony
$html = file_get_contents(__DIR__ . "/vysledky.html");

// Priprava radku tabulky
$radky = "";
$poradi = 1;

foreach ($vysledky as $vysledek) {
    $radky .= "<tr>";
    $radky .= "<td>" . $poradi . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["jmeno"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["score"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["cas"]) . "</td>";
    $radky .= "<td>" . htmlspecialchars($vysledek["vytvoreno"]) . "</td>";
    $radky .= "</tr>";
    $poradi++;
}

// Vlozeni vysledku do HTML sablony
$html = str_replace("<!-- Vysledky z databaze -->", $radky, $html);

// Zobrazeni stranky
echo $html;