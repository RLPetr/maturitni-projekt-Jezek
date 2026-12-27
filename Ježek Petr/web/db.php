<?php

// Cesta k databazi
$cesta = __DIR__ . "/../databaze/dino_run.db";

// Pripojeni k databazi
$spojeni = new PDO("sqlite:" . $cesta);
$spojeni->setAttribute(PDO::ATTR_ERRMODE, PDO::ERRMODE_EXCEPTION);
$spojeni->exec("PRAGMA foreign_keys = ON");