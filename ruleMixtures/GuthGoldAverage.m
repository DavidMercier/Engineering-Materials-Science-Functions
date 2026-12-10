%% Copyright 2026 MERCIER David
function guthGoldAverage = GuthGoldAverage(propM, volumeFraction, varargin)
%% Function giving the Guth-Gold average
% Spherical-particle reinforcement:
% E_c / E_m = 1 + 2.5*phi + 14.1*phi^2

% author: david9684@gmail.com

if nargin < 2
    volumeFraction = 0.3; % fraction in [0, 1]
end
if nargin < 1
    propM = 100; % Property of the matrix
end

if ~isnumeric(propM) || ~isscalar(propM) || ~isfinite(propM) || propM <= 0
    error('GuthGoldAverage:InvalidMatrixProperty', 'propM must be a positive finite scalar.');
end
if ~isnumeric(volumeFraction) || any(~isfinite(volumeFraction(:))) || any(volumeFraction(:) < 0) || any(volumeFraction(:) > 1)
    error('GuthGoldAverage:InvalidVolumeFraction', 'volumeFraction must contain finite values in [0, 1].');
end

guthGoldAverage = propM .* (1 + 2.5.*volumeFraction + 14.1.*volumeFraction.^2);

end
