{ pkgs ? import (fetchTarball "https://github.com/NixOS/nixpkgs/archive/refs/tags/25.05.tar.gz") {} }:
with pkgs;
let
  pythonpkg = python3.withPackages(ps: with ps; [
    osmnx
    matplotlib
    rasterio
    geopandas
  ]);
in
mkShell {
  buildInputs = [
    pythonpkg
  ];
}
