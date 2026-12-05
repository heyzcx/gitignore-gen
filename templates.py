"""Built-in .gitignore templates, one entry per stack or platform.

Each value is the plain text of a .gitignore section for that stack.
Templates are intentionally compact but cover the files that stack
actually produces; they mirror the well-known community templates.
"""

TEMPLATES = {
    "python": """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
MANIFEST
.venv/
venv/
env/
ENV/
.env
.pytest_cache/
.coverage
htmlcov/
.mypy_cache/
.ruff_cache/
.pytype/
""",
    "node": """# Node.js
node_modules/
npm-debug.log*
yarn-debug.log*
yarn-error.log*
.pnpm-debug.log*
package-lock.json
yarn.lock
pnpm-lock.yaml
dist/
build/
.next/
.nuxt/
.cache/
coverage/
.env
.env.local
.env.*.local
*.log
""",
    "go": """# Go
*.exe
*.exe~
*.dll
*.so
*.dylib
*.test
*.out
bin/
dist/
vendor/
""",
    "rust": """# Rust
/target/
**/*.rs.bk
Cargo.lock
*.pdb
""",
    "java": """# Java
*.class
*.log
*.ctxt
.mtj.tmp/
*.jar
*.war
*.nar
*.ear
*.zip
*.tar.gz
*.rar
hs_err_pid*
target/
.gradle/
build/
out/
.idea/
*.iml
""",
    "ruby": """# Ruby
*.gem
*.rbc
/.config
/coverage/
/InstalledFiles
/pkg/
/spec/reports/
/spec/examples.txt
/test/tmp/
/test/version_tmp/
/tmp/
.bundle/
vendor/bundle/
log/
*.log
""",
    "php": """# PHP
/vendor/
composer.lock
.env
*.log
/cache/
/storage/*.key
""",
    "swift": """# Swift
.DS_Store
build/
DerivedData/
*.xcodeproj/
*.xcworkspace/
Pods/
*.ipa
*.dSYM.zip
*.dSYM
""",
    "android": """# Android
*.iml
.gradle
/local.properties
/.idea/
.DS_Store
/build
/captures
.externalNativeBuild
.cxx
local.properties
*.apk
*.aab
""",
    "macos": """# macOS
.DS_Store
.AppleDouble
.LSOverride
Icon
._*
.DocumentRevisions-V100
.fseventsd
.Spotlight-V100
.TemporaryItems
.Trashes
.VolumeIcon.icns
.com.apple.timemachine.donotpresent
.AppleDB
.AppleDesktop
Network Trash Folder
Temporary Items
.apdisk
""",
    "windows": """# Windows
Thumbs.db
Thumbs.db:encryptable
ehthumbs.db
ehthumbs_vista.db
*.stackdump
[Dd]esktop.ini
$RECYCLE.BIN/
*.cab
*.msi
*.msix
*.msm
*.msp
*.lnk
""",
    "linux": """# Linux
*~
.fuse_hidden*
.directory
.Trash-*
.nfs*
""",
    "vscode": """# Visual Studio Code
.vscode/*
!.vscode/settings.json
!.vscode/tasks.json
!.vscode/launch.json
!.vscode/extensions.json
*.code-workspace
""",
    "terraform": """# Terraform
*.tfstate
*.tfstate.*
*.tfvars
!*.tfvars.example
.terraform/
.terraform.lock.hcl
crash.log
override.tf
override.tf.json
*_override.tf
*_override.tf.json
""",
    "latex": """# LaTeX
*.aux
*.bbl
*.blg
*.log
*.out
*.toc
*.pdf
*.synctex.gz
*.fdb_latexmk
*.fls
""",
}
