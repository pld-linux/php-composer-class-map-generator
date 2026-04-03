%define		pkgname	class-map-generator
Summary:	Utilities to scan PHP code and generate class maps
Name:		php-composer-%{pkgname}
Version:	1.7.2
Release:	1
License:	MIT
Group:		Development/Libraries
Source0:	https://github.com/composer/class-map-generator/archive/%{version}/%{pkgname}-%{version}.tar.gz
# Source0-md5:	a8fd604d8df945aa9b0b7701495b9eea
URL:		https://github.com/composer/class-map-generator
Requires:	php(core) >= 7.2
Requires:	php(pcre)
Requires:	php(spl)
Requires:	php-composer-pcre
Requires:	php-symfony-Finder
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Utilities to scan PHP code and generate class maps.

Originally written as part of composer/composer, now extracted and
made available as a stand-alone library.

%prep
%setup -q -n %{pkgname}-%{version}

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{php_data_dir}/Composer/ClassMapGenerator
cp -a src/* $RPM_BUILD_ROOT%{php_data_dir}/Composer/ClassMapGenerator

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc *.md LICENSE
# NOTE: dir shared with composer
%dir %{php_data_dir}/Composer
%{php_data_dir}/Composer/ClassMapGenerator
