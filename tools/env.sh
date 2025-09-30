apt-get update

# black for python
pip install black

# clang-format for c/c++
apt-get install clang-format

# shfmt
wget https://github.com/mvdan/sh/releases/download/v3.3.1/shfmt_v3.3.1_linux_amd64
mv shfmt_v3.3.1_linux_amd64 /usr/local/bin/shfmt
# chmod +x /usr/local/bin/shfmt
# export PATH="/usr/local/bin:$PATH"  # 加入到环境变量中去

# prettier 
apt-get install nodejs
apt-get install npm
# 如果运行npm，出现错误：Getting GLIBC_2.28 not found。可以尝试以下两个指令：
# apt-get remove nodejs
# nvm install 16.15.1
npm install -g prettier

# css
npm install --save-dev prettier-plugin-css

# sql-formatter
npm install --location=global sql-formatter

# ruby 
source /etc/profile.d/rvm.sh
rvm install 3.0.0
# rubocop
# gem install rubocop
# prettier/plugin
# npm install --global prettier @prettier/plugin-ruby # 全局安装
npm install --save-dev prettier prettier-plugin-ruby # 局部安装

# gofmt
# 首先离线安装go https://www.runoob.com/go/go-environment.html
go install golang.org/x/tools/cmd/gofmt@latest

# php-cs-fixer
apt-get install php-cli
curl -sS https://getcomposer.org/installer | php
mv composer.phar /usr/local/bin/composer
composer global require friendsofphp/php-cs-fixer
# export PATH="$PATH:$HOME/.composer/vendor/bin" # 加入到环境变量中去

# scala
# 先安装cs
$ curl -fLo /usr/local/bin/cs https://github.com/coursier/coursier/releases/download/v2.0.16/cs-x86_64-pc-linux && chmod +x /usr/local/bin/cs
# 在线安装scalafmt
cs install scalafmt
# 离线安装scalafmt
wget https://github.com/scalameta/scalafmt/releases/download/v3.7.3/scalafmt-linux-glibc
mv scalafmt-linux-glibc scalafmt
mv scalafmt /usr/local/bin
# chmod +x /usr/local/bin/scalafmt

# perl
apt-get install perltidy
# export PATH="$PATH:/root/.dotnet/tools" # 加入到环境变量中去 
# export DOTNET_ROOT=/usr/local/sdk-6.0.408

# c#
dotnet tool install --global CSharpier

chmod +x /usr/local/bin/*
new_path="/usr/local/bin:$HOME/.composer/vendor/bin:/root/.dotnet/tools"
echo 'export PATH="'$new_path:$PATH'"' >> ~/.bashrc
echo 'export DOTNET_ROOT=/usr/local/sdk-6.0.408' >> ~/.bashrc
source ~/.bashrc


########################################## continue###########################
# java
java_path=/usr/local/jdk17
wget https://download.oracle.com/java/17/latest/jdk-17_linux-x64_bin.tar.gz
mkdir $java_path
mv jdk-17_linux-x64_bin.tar.gz $java_path
tar -xvf /usr/local/jdk17/jdk-17_linux-x64_bin.tar.gz -C $java_path
echo 'export JAVA_HOME="/usr/local/jdk17/jdk-17.0.7"' >> ~/.bashrc
echo 'export PATH="$JAVA_HOME/bin:$PATH"' >> ~/.bashrc
# new_path="/usr/local/jdk17/jdk-17.0.7/bin"
# echo 'export PATH="'$new_path:$PATH'"' >> ~/.bashrc
source ~/.bashrc
# 要提前删除已有的java环境路径


# swift
swift_path=/usr/local/swift5.8
wget https://download.swift.org/swift-5.8-release/ubuntu1804/swift-5.8-RELEASE/swift-5.8-RELEASE-ubuntu18.04.tar.gz
mkdir $swift_path
mv swift-5.8-RELEASE-ubuntu18.04.tar.gz $swift_path
tar -xvf /usr/local/swift5.8/swift-5.8-RELEASE-ubuntu18.04.tar.gz -C $swift_path
new_path="/usr/local/swift5.8/swift-5.8-RELEASE-ubuntu18.04/usr/bin"
echo 'export PATH="'$new_path:$PATH'"' >> ~/.bashrc
source ~/.bashrc

# swift 依赖
apt-get install clang libicu-dev
VERSION=508.0.0
git clone https://github.com/apple/swift-format.git
cd swift-format
git checkout "tags/$VERSION"
swift build -c release
cp .build/release/swift-format /usr/local/bin/


# Rust
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
source $HOME/.cargo/env
rustup update


scala
curl -fL  "https://github.com/coursier/launchers/raw/master/cs-x86_64-pc-linux.gz" | gzip -d > /usr/local/bin/cs
chmod +x /usr/local/bin/cs
/usr/local/bin/cs setup
wget https://github.com/scalameta/scalafmt/releases/download/v3.7.3/scalafmt-linux-glibc
mv scalafmt-linux-glibc scalafmt
mv scalafmt /usr/local/bin
chmod +x /usr/local/bin/scalafmt

# # R
# apt-get install r-base
# # R 命令行执行
# R
# install.packages("formatR")
# q()
# # 

pip install func_timeout