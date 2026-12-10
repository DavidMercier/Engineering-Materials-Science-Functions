%% Copyright 2026 MERCIER David
function hirschAverage = HirschAverage(propM, propF, volumeFraction, couplingFactor, varargin)
%% Function giving the Hirsch average
% Hirsch model: E = x*E_Voigt + (1-x)*E_Reuss
% x in [0, 1] is the stress-transfer coupling factor.

% author: david9684@gmail.com

if nargin < 4
    couplingFactor = 0.4;
end
if nargin < 3
    volumeFraction = 0.3; % fraction in [0, 1]
end
if nargin < 2
    propF = 400; % Property of the reinforcement
end
if nargin < 1
    propM = 100; % Property of the matrix
end

if ~isnumeric(propM) || ~isscalar(propM) || ~isfinite(propM) || propM <= 0
    error('HirschAverage:InvalidMatrixProperty', 'propM must be a positive finite scalar.');
end
if ~isnumeric(propF) || ~isscalar(propF) || ~isfinite(propF) || propF <= 0
    error('HirschAverage:InvalidFiberProperty', 'propF must be a positive finite scalar.');
end
if ~isnumeric(volumeFraction) || any(~isfinite(volumeFraction(:))) || any(volumeFraction(:) < 0) || any(volumeFraction(:) > 1)
    error('HirschAverage:InvalidVolumeFraction', 'volumeFraction must contain finite values in [0, 1].');
end
if ~isnumeric(couplingFactor) || ~isscalar(couplingFactor) || ~isfinite(couplingFactor) || couplingFactor < 0 || couplingFactor > 1
    error('HirschAverage:InvalidCouplingFactor', 'couplingFactor must be a finite scalar in [0, 1].');
end

voigt = volumeFraction.*propF + (1-volumeFraction).*propM;
reuss = ((volumeFraction./propF) + ((1-volumeFraction)./propM)).^(-1);
hirschAverage = couplingFactor.*voigt + (1-couplingFactor).*reuss;

end
