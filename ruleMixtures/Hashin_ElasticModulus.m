%% Copyright 2014 MERCIER David
function HashinAverage = Hashin_ElasticModulus(E_M, E_F, Poisson_M, ...
    Poisson_F, volumeFraction, varargin)
%% Function giving the Hashin average
% From D.M. Karpinos, Composite Materials, Handbook. Kiev: Naukova Dumka 1985

% author: david9684@gmail.com

% Calculation of Young's modulus in the longitudinal direction E1 of a
% composite (transversely isotropic fibers and isotropic matrix)

if nargin < 5
    volumeFraction = 0.3; % fraction in [0, 1]
end

if nargin < 4
    Poisson_F = 0.3; % Poisson's ratio of the fibers
end

if nargin < 3
    Poisson_M = 0.3; % Poisson's ratio of the matrix
end

if nargin < 2
    E_F = 400; % Elastic modulus of the fibers (GPa)
end

if nargin < 1
    E_M = 100; % Elastic modulus of the matrix (GPa)
end

if ~isnumeric(E_M) || ~isscalar(E_M) || ~isfinite(E_M) || E_M <= 0
    error('Hashin_ElasticModulus:InvalidMatrixModulus', 'E_M must be a positive finite scalar.');
end
if ~isnumeric(E_F) || ~isscalar(E_F) || ~isfinite(E_F) || E_F <= 0
    error('Hashin_ElasticModulus:InvalidFiberModulus', 'E_F must be a positive finite scalar.');
end
if ~isnumeric(Poisson_M) || ~isscalar(Poisson_M) || ~isfinite(Poisson_M) || Poisson_M <= -1 || Poisson_M >= 0.5
    error('Hashin_ElasticModulus:InvalidPoissonMatrix', 'Poisson_M must be in (-1, 0.5).');
end
if ~isnumeric(Poisson_F) || ~isscalar(Poisson_F) || ~isfinite(Poisson_F) || Poisson_F <= -1 || Poisson_F >= 0.5
    error('Hashin_ElasticModulus:InvalidPoissonFiber', 'Poisson_F must be in (-1, 0.5).');
end
if ~isnumeric(volumeFraction) || any(~isfinite(volumeFraction(:))) || any(volumeFraction(:) < 0) || any(volumeFraction(:) > 1)
    error('Hashin_ElasticModulus:InvalidVolumeFraction', 'volumeFraction must contain finite values in [0, 1].');
end

L_m = 1 - Poisson_M - 2.*Poisson_M.^2;
L_f = 1 - Poisson_F - 2.*Poisson_F.^2;

HashinAverage = E_F.*volumeFraction + E_M.*(1-volumeFraction) + ...
    (2.*(Poisson_F-Poisson_M).^2.*volumeFraction.*(1-volumeFraction).*(1-Poisson_F)) ./ ...
    (E_M.*(1-Poisson_M).*L_f + E_F.*(L_m.*(1-volumeFraction)+(1-Poisson_M).*volumeFraction));

end