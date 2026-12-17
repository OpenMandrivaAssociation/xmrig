Name:		xmrig
Version:	6.27.0
Release:	1
Source0:	https://github.com/xmrig/xmrig/archive/refs/tags/v%{version}.tar.gz
Summary:	Crypto currency miner supporting Monero
URL:		https://github.com/xmrig/xmrig
License:	GPL-3.0
Group:		Servers
BuildRequires:	cmake
BuildRequires:	pkgconfig(hwloc)
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(libuv)
BuildSystem:	cmake

%patchlist
# dropped (no longer applies): xmrig-6.26.0-allow-donate-level-0.patch

%description
XMRig is a high performance, open source, cross platform RandomX, KawPow,
CryptoNight and GhostRider unified CPU/GPU miner and RandomX benchmark.

%prep -a
# X509_get_subject_name returns const in OpenSSL 4. The name belongs to
# the certificate this function just created, and it is filled in here.
sed -i 's/auto name = X509_get_subject_name(m_x509);/X509_NAME *name = const_cast<X509_NAME *>(X509_get_subject_name(m_x509));/' src/base/net/tls/TlsGen.cpp

%install
mkdir -p %{buildroot}%{_bindir}
install -m 755 _OMV_rpm_build/xmrig %{buildroot}%{_bindir}/

%files
%{_bindir}/xmrig
