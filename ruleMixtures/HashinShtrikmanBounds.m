%% Copyright 2026 MERCIER David
function [hsLower, hsUpper, nuLower, nuUpper] = HashinShtrikmanBounds(E_M, E_F, Poisson_M, Poisson_F, volumeFraction, varargin)
%% Function giving Hashin-Shtrikman lower and upper bounds
% The bounds are returned for isotropic two-phase composites.

% author: david9684@gmail.com

if nargin < 5
    volumeFraction = 0.3; % fraction in [0, 1]
end
if nargin < 4
    Poisson_F = 0.3;
end
if nargin < 3
    Poisson_M = 0.3;
end
if nargin < 2
    E_F = 400; % GPa
end
if nargin < 1
    E_M = 100; % GPa
end

if ~isnumeric(E_M) || ~isscalar(E_M) || ~isfinite(E_M) || E_M <= 0
    error('HashinShtrikmanBounds:InvalidMatrixModulus', 'E_M must be a positive finite scalar.');
end
if ~isnumeric(E_F) || ~isscalar(E_F) || ~isfinite(E_F) || E_F <= 0
    error('HashinShtrikmanBounds:InvalidFiberModulus', 'E_F must be a positive finite scalar.');
end
if ~isnumeric(Poisson_M) || ~isscalar(Poisson_M) || ~isfinite(Poisson_M) || Poisson_M <= -1 || Poisson_M >= 0.5
    error('HashinShtrikmanBounds:InvalidPoissonMatrix', 'Poisson_M must be in (-1, 0.5).');
end
if ~isnumeric(Poisson_F) || ~isscalar(Poisson_F) || ~isfinite(Poisson_F) || Poisson_F <= -1 || Poisson_F >= 0.5
    error('HashinShtrikmanBounds:InvalidPoissonFiber', 'Poisson_F must be in (-1, 0.5).');
end
if ~isnumeric(volumeFraction) || any(~isfinite(volumeFraction(:))) || any(volumeFraction(:) < 0) || any(volumeFraction(:) > 1)
    error('HashinShtrikmanBounds:InvalidVolumeFraction', 'volumeFraction must contain finite values in [0, 1].');
end

vf = volumeFraction;
vm = 1 - vf;

K_M = E_M ./ (3 .* (1 - 2 .* Poisson_M));
K_F = E_F ./ (3 .* (1 - 2 .* Poisson_F));
G_M = E_M ./ (2 .* (1 + Poisson_M));
G_F = E_F ./ (2 .* (1 + Poisson_F));

if abs(K_F - K_M) < eps && abs(G_F - G_M) < eps
    hsLower = E_M .* ones(size(vf));
    hsUpper = hsLower;
    nuLower = Poisson_M .* ones(size(vf));
    nuUpper = nuLower;
    return;
end

K12 = K_M + vf ./ (1./(K_F - K_M) + 3.*vm./(3.*K_M + 4.*G_M));
K21 = K_F + vm ./ (1./(K_M - K_F) + 3.*vf./(3.*K_F + 4.*G_F));

G12 = G_M + vf ./ (1./(G_F - G_M) + 6.*vm.*(K_M + 2.*G_M)./(5.*G_M.*(3.*K_M + 4.*G_M)));
G21 = G_F + vm ./ (1./(G_M - G_F) + 6.*vf.*(K_F + 2.*G_F)./(5.*G_F.*(3.*K_F + 4.*G_F)));

KLower = min(K12, K21);
KUpper = max(K12, K21);
GLower = min(G12, G21);
GUpper = max(G12, G21);

hsLower = 9.*KLower.*GLower ./ (3.*KLower + GLower);
hsUpper = 9.*KUpper.*GUpper ./ (3.*KUpper + GUpper);

nuLower = (3.*KLower - 2.*GLower) ./ (2.*(3.*KLower + GLower));
nuUpper = (3.*KUpper - 2.*GUpper) ./ (2.*(3.*KUpper + GUpper));

end
