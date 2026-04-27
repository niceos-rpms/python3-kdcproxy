%global realname kdcproxy

Name:           python3-%{realname}
Version:        1.0.0
Release:        1%{?dist}
Summary:        Python library for Kerberos KDC proxying
Summary(ru):    Библиотека Python для проксирования Kerberos KDC
License:        MIT
URL:            https://github.com/latchset/kdcproxy
Source0:        https://github.com/latchset/kdcproxy/releases/download/v%{version}/%{realname}-%{version}.tar.gz

Patch0:         https://src.fedoraproject.org/rpms/python-kdcproxy/raw/rawhide/f/Drop-coverage-from-tests.patch
Patch1:         https://src.fedoraproject.org/rpms/python-kdcproxy/raw/rawhide/f/Use-exponential-backoff-for-connection-retries.patch
Patch2:         https://src.fedoraproject.org/rpms/python-kdcproxy/raw/rawhide/f/Use-dedicated-kdcproxy-logger.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  git

BuildRequires:  python3-devel
BuildRequires:  python3-dns
BuildRequires:  python3-pyasn1
# BuildRequires:  python3-pytest
BuildRequires:  python3-setuptools

Requires:       python3

%description
kdcproxy is a Python library implementing a Kerberos KDC proxy, typically used to forward Kerberos requests over HTTP
in environments where direct access to the KDC is restricted.

%description -l ru
kdcproxy — библиотека Python, реализующая прокси Kerberos KDC. Обычно она используется для пересылки Kerberos-запросов
по HTTP в средах, где прямой доступ к KDC ограничен.

%prep
%autosetup -S git -n %{realname}-%{version} -p1

%build
%py3_build

%install
%py3_install

%check
%{__python3} -m pytest

%files
%license COPYING
%doc README
%{python3_sitelib}/%{realname}/
%{python3_sitelib}/%{realname}-%{version}-*.egg-info

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
