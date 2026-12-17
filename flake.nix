{
  description = "open-reach: Garmin inReach BLE protocol docs, protobuf schemas, CLI, and Web UI";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixpkgs-unstable";
  };

  outputs = { self, nixpkgs }:
    let
      systems = [ "aarch64-darwin" "x86_64-darwin" "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
    in
    {
      packages = forAllSystems (pkgs:
        let
          python = pkgs.python3;
          open-reach = python.pkgs.buildPythonApplication {
            pname = "open-reach";
            version = "0.1.0";
            pyproject = true;
            src = ./.;
            build-system = [ python.pkgs.setuptools ];
            dependencies = [
              python.pkgs.bleak
              python.pkgs.protobuf
            ];
            doCheck = true;
            checkPhase = ''
              python3 -m unittest discover -s tests -v
            '';
          };
        in
        {
          default = open-reach;
          inherit open-reach;
        }
      );

      apps = forAllSystems (pkgs: {
        default = {
          type = "app";
          program = "${self.packages.${pkgs.stdenv.hostPlatform.system}.default}/bin/open-reach";
        };
      });

      devShells = forAllSystems (pkgs: {
        default = pkgs.mkShell {
          packages = [
            pkgs.protobuf
            (pkgs.python3.withPackages (ps: [ ps.bleak ps.protobuf ]))
          ];
        };
      });
    };
}
